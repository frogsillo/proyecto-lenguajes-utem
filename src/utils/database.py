"""
MÓDULO DE BASE DE DATOS LOCAL RELACIONAL (SQLite 3 + Sincronización JSON)
Asignatura: Lenguajes de Programación (UTEM)

Provee persistencia real en disco local (`data/tienda.db`) utilizando el motor
`sqlite3` integrado en la biblioteca estándar de Python (cero dependencias externas).
Cada transacción de compra o actualización administrativa se persiste con atomicidad
ACID en SQLite y se sincroniza automáticamente con `catalogo_tienda.json` y
`data/catalogo_tienda.json` para mantener la integración aditiva con los 3 paradigmas.
"""

import os
import json
import sqlite3
import random
from datetime import datetime
from typing import Dict, List, Any, Tuple

DIRECTORIO_RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUTA_DB = os.path.join(DIRECTORIO_RAIZ, "data", "tienda.db")
RUTAS_JSON = [
    os.path.join(DIRECTORIO_RAIZ, "catalogo_tienda.json"),
    os.path.join(DIRECTORIO_RAIZ, "data", "catalogo_tienda.json"),
]


def _conectar() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(RUTA_DB), exist_ok=True)
    conn = sqlite3.connect(RUTA_DB)
    conn.row_factory = sqlite3.Row
    return conn


def _sincronizar_json_desde_db(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    """Exporta el estado actual de la tabla `productos` a los archivos JSON del catálogo."""
    filas = conn.execute("SELECT * FROM productos ORDER BY id ASC").fetchall()
    productos = [dict(f) for f in filas]
    payload = {
        "tienda": "Parrilleros UTEM - Tienda Oficial Retail",
        "moneda": "CLP",
        "productos": productos,
    }
    for ruta in RUTAS_JSON:
        if os.path.exists(os.path.dirname(ruta)):
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
    return productos


def inicializar_db() -> None:
    """Crea las tablas SQLite y carga el catálogo inicial desde JSON si la BD está vacía."""
    with _conectar() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS productos (
                id TEXT PRIMARY KEY,
                nombre TEXT NOT NULL,
                marca TEXT,
                categoria TEXT NOT NULL,
                precio REAL NOT NULL,
                unidad TEXT NOT NULL,
                stock REAL NOT NULL,
                sustituto_id TEXT,
                descripcion TEXT,
                imagen_url TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pedidos (
                id TEXT PRIMARY KEY,
                fecha TEXT NOT NULL,
                cliente TEXT NOT NULL,
                metodo_pago TEXT NOT NULL,
                estado TEXT NOT NULL,
                tracking TEXT NOT NULL,
                total REAL NOT NULL,
                rma_estado TEXT NOT NULL,
                items_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )

        # Sembrar productos desde JSON si la tabla está vacía
        count_prod = conn.execute("SELECT COUNT(*) FROM productos").fetchone()[0]
        if count_prod == 0:
            ruta_semilla = next((r for r in RUTAS_JSON if os.path.exists(r)), None)
            if ruta_semilla:
                with open(ruta_semilla, "r", encoding="utf-8") as f:
                    cat = json.load(f)
                for p in cat.get("productos", []):
                    conn.execute(
                        """
                        INSERT OR REPLACE INTO productos
                        (id, nombre, marca, categoria, precio, unidad, stock, sustituto_id, descripcion, imagen_url)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            p["id"],
                            p["nombre"],
                            p.get("marca", "Parrilleros UTEM"),
                            p["categoria"],
                            float(p["precio"]),
                            p["unidad"],
                            float(p["stock"]),
                            p.get("sustituto_id"),
                            p.get("descripcion", ""),
                            p.get("imagen_url", ""),
                        ),
                    )

        # Sembrar pedidos iniciales demostrativos si la tabla está vacía
        count_ped = conn.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0]
        if count_ped == 0:
            semillas = [
                (
                    "UTEM-2026-8410",
                    "22/11/2026 18:15",
                    "Invitado (Guest)",
                    "Tarjeta Crédito Sandbox (3 cuotas)",
                    "Entregado",
                    "CLX-994821-RM",
                    91866.0,
                    "Sin solicitudes",
                    json.dumps([{"nombre": "Lomo Vetado Vacuno", "cantidad": 3, "precio": 14990}], ensure_ascii=False),
                    "2026-11-22T18:15:00",
                ),
                (
                    "UTEM-2026-8752",
                    "25/11/2026 12:40",
                    "Estudiante UTEM",
                    "Transferencia Bancaria Sandbox",
                    "En Preparación",
                    "STK-331094-RM",
                    42970.0,
                    "Sin solicitudes",
                    json.dumps([{"nombre": "Punta Picana Vacuno", "cantidad": 2, "precio": 12990}], ensure_ascii=False),
                    "2026-11-25T12:40:00",
                ),
            ]
            conn.executemany(
                """
                INSERT INTO pedidos
                (id, fecha, cliente, metodo_pago, estado, tracking, total, rma_estado, items_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                semillas,
            )
        conn.commit()


def obtener_catalogo_db() -> Dict[str, Any]:
    inicializar_db()
    with _conectar() as conn:
        filas = conn.execute("SELECT * FROM productos ORDER BY id ASC").fetchall()
        return {
            "tienda": "Parrilleros UTEM - Tienda Oficial Retail",
            "moneda": "CLP",
            "productos": [dict(f) for f in filas],
        }


def obtener_pedidos_db() -> List[Dict[str, Any]]:
    inicializar_db()
    with _conectar() as conn:
        filas = conn.execute("SELECT * FROM pedidos ORDER BY created_at DESC").fetchall()
        resultado = []
        for f in filas:
            d = dict(f)
            d["metodoPago"] = d.pop("metodo_pago")
            d["rmaEstado"] = d.pop("rma_estado")
            d["items"] = json.loads(d.pop("items_json"))
            resultado.append(d)
        return resultado


def actualizar_stocks_db(cambios: List[Dict[str, Any]]) -> Tuple[int, List[Dict[str, Any]]]:
    """Actualiza el stock en SQLite y sincroniza los archivos JSON."""
    inicializar_db()
    actualizados = 0
    with _conectar() as conn:
        for c in cambios:
            pid = c.get("id")
            val = float(c.get("stock", 0))
            if pid and val >= 0:
                cur = conn.execute(
                    "UPDATE productos SET stock = ? WHERE id = ?",
                    (round(val, 2), pid),
                )
                actualizados += cur.rowcount
        conn.commit()
        productos = _sincronizar_json_desde_db(conn)
    return actualizados, productos


def procesar_compra_db(
    cliente: str, metodo_pago: str, total: float, items: List[Dict[str, Any]]
) -> Tuple[bool, Dict[str, Any]]:
    """
    Valida stock real en SQLite, descuenta inventario atómicamente, guarda el pedido
    en `pedidos` y sincroniza los archivos JSON en disco.
    """
    inicializar_db()
    with _conectar() as conn:
        # 1. Validar stock disponible de cada ítem antes de descontar
        for it in items:
            pid = it.get("id")
            cant = round(float(it.get("cantidad", 0)), 2)
            if cant <= 0:
                continue
            fila = conn.execute("SELECT nombre, stock, unidad FROM productos WHERE id = ?", (pid,)).fetchone()
            if not fila:
                return False, {"error": f"Producto no encontrado en BD: {pid}"}
            if fila["stock"] < cant - 1e-6:
                return False, {
                    "error": f"Stock insuficiente para {fila['nombre']}: solicitaste {cant} {fila['unidad']}, pero solo quedan {fila['stock']} {fila['unidad']} en bodega."
                }

        # 2. Descontar stock real en SQLite
        for it in items:
            pid = it.get("id")
            cant = round(float(it.get("cantidad", 0)), 2)
            if cant > 0:
                conn.execute(
                    "UPDATE productos SET stock = ROUND(MAX(0, stock - ?), 2) WHERE id = ?",
                    (cant, pid),
                )

        # 3. Registrar pedido en tabla pedidos
        num_orden = f"UTEM-2026-{random.randint(1000, 9999)}"
        tracking = f"CLX-{random.randint(100000, 999999)}-RM"
        ahora = datetime.now()
        fecha_str = ahora.strftime("%d/%m/%Y %H:%M")

        conn.execute(
            """
            INSERT INTO pedidos
            (id, fecha, cliente, metodo_pago, estado, tracking, total, rma_estado, items_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                num_orden,
                fecha_str,
                cliente,
                metodo_pago,
                "Recibido",
                tracking,
                round(float(total), 2),
                "Sin solicitudes",
                json.dumps(items, ensure_ascii=False),
                ahora.isoformat(),
            ),
        )
        conn.commit()
        productos_actualizados = _sincronizar_json_desde_db(conn)

    return True, {
        "status": "ok",
        "orden": {
            "id": num_orden,
            "fecha": fecha_str,
            "cliente": cliente,
            "metodoPago": metodo_pago,
            "estado": "Recibido",
            "tracking": tracking,
            "total": round(float(total), 2),
            "rmaEstado": "Sin solicitudes",
            "items": items,
        },
        "productos": productos_actualizados,
    }


def actualizar_pedido_db(id_orden: str, estado: str = None, rma_estado: str = None) -> bool:
    inicializar_db()
    with _conectar() as conn:
        if estado is not None:
            conn.execute("UPDATE pedidos SET estado = ? WHERE id = ?", (estado, id_orden))
        if rma_estado is not None:
            conn.execute("UPDATE pedidos SET rma_estado = ? WHERE id = ?", (rma_estado, id_orden))
        conn.commit()
    return True
