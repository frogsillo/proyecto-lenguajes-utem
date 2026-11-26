import json
import os
import urllib.parse

REPO_DIR = '/home/frog/.gemini/antigravity/scratch/proyecto_lenguajes'

def make_svg(bg1, bg2, icon_svg, label, sublabel):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="280" viewBox="0 0 400 280">
  <defs>
    <linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect width="400" height="280" fill="url(#g)"/>
  <circle cx="200" cy="118" r="74" fill="rgba(255,255,255,0.16)"/>
  <g transform="translate(152,70)">{icon_svg}</g>
  <rect x="24" y="210" width="352" height="50" rx="10" fill="rgba(17,24,39,0.72)"/>
  <text x="200" y="233" font-family="Inter,Arial,sans-serif" font-size="16" font-weight="800" fill="#ffffff" text-anchor="middle">{label}</text>
  <text x="200" y="251" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="600" fill="#d1fae5" text-anchor="middle">{sublabel}</text>
</svg>'''
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg)

# Iconos SVG vectoriales limpios por tipo de producto (96x96)
ICON_STEAK = '<path d="M18 32c10-16 36-22 54-12 16 9 18 28 8 42-10 14-34 20-52 12-16-8-20-26-10-42z" fill="#b91c1c" stroke="#fecaca" stroke-width="4"/><path d="M28 42c12-6 26-4 38 4M32 56c10-4 20-2 28 4" stroke="#fca5a5" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="62" cy="36" r="7" fill="#fef2f2"/>'
ICON_SAUSAGE = '<path d="M16 56c8 14 28 18 46 8 16-9 22-26 16-40-2-4-8-4-10 0-4 10-12 20-24 26-10 5-20 4-26-2-3-3-6 2-2 8z" fill="#c2410c" stroke="#fed7aa" stroke-width="3"/><path d="M30 46l6 8M48 38l5 8M62 28l6 6" stroke="#ffedd5" stroke-width="2.5" stroke-linecap="round"/>'
ICON_VEGGIE = '<circle cx="48" cy="48" r="32" fill="#15803d" stroke="#bbf7d0" stroke-width="4"/><path d="M30 50c8-14 28-14 36 0-8 14-28 14-36 0z" fill="#4ade80"/><circle cx="48" cy="48" r="6" fill="#14532d"/>'
ICON_PEPPER = '<path d="M48 22c-16 0-26 12-26 28 0 18 10 30 26 30s26-12 26-30c0-16-10-28-26-28z" fill="#dc2626" stroke="#fecaca" stroke-width="3"/><path d="M48 22c0-8 4-12 10-14" stroke="#16a34a" stroke-width="5" fill="none" stroke-linecap="round"/>'
ICON_CHARCOAL = '<polygon points="24,68 38,32 58,36 74,66 48,78" fill="#1f2937" stroke="#9ca3af" stroke-width="3"/><polygon points="34,58 48,40 62,60" fill="#ea580c" opacity="0.85"/><circle cx="48" cy="24" r="4" fill="#fb923c"/><circle cx="60" cy="28" r="3" fill="#fdba74"/>'
ICON_SALT = '<rect x="26" y="24" width="44" height="54" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="3"/><rect x="30" y="16" width="36" height="10" rx="3" fill="#475569"/><circle cx="40" cy="48" r="3" fill="#94a3b8"/><circle cx="52" cy="44" r="3" fill="#94a3b8"/><circle cx="48" cy="58" r="3" fill="#94a3b8"/><text x="48" y="72" font-family="Arial" font-size="11" font-weight="bold" fill="#334155" text-anchor="middle">SAL</text>'
ICON_DRINK = '<rect x="34" y="26" width="28" height="54" rx="6" fill="#0284c7" stroke="#bae6fd" stroke-width="3"/><rect x="40" y="14" width="16" height="12" rx="2" fill="#e0f2fe"/><rect x="34" y="44" width="28" height="16" fill="#ffffff" opacity="0.9"/><text x="48" y="56" font-family="Arial" font-size="9" font-weight="bold" fill="#0369a1" text-anchor="middle">2.5L</text>'
ICON_CHEESE = '<path d="M18 62L48 24l32 38H18z" fill="#eab308" stroke="#fef08a" stroke-width="3"/><circle cx="44" cy="48" r="4" fill="#ca8a04"/><circle cx="56" cy="54" r="3" fill="#ca8a04"/><circle cx="36" cy="55" r="3" fill="#ca8a04"/>'
ICON_SAUCE = '<rect x="30" y="28" width="36" height="50" rx="8" fill="#15803d" stroke="#bbf7d0" stroke-width="3"/><rect x="36" y="16" width="24" height="12" rx="3" fill="#dc2626"/><circle cx="48" cy="54" r="10" fill="#dcfce7"/>'

productos_24 = [
    {
        "id": "prod_01",
        "nombre": "Lomo Vetado Vacuno",
        "marca": "Carnes Selección UTEM",
        "categoria": "carnico",
        "precio": 14990,
        "unidad": "kg",
        "stock": 3.0,
        "sustituto_id": "prod_02",
        "descripcion": "Corte parrillero premium por excelencia con veteado de grasa infiltrada que garantiza terneza y máxima jugosidad a las brasas.",
        "imagen_url": make_svg("#7f1d1d", "#b91c1c", ICON_STEAK, "Lomo Vetado Vacuno", "Corte Premium · Stock Crítico 3.0 kg")
    },
    {
        "id": "prod_02",
        "nombre": "Sobrecostilla Vacuno",
        "marca": "Tradición Ganadera",
        "categoria": "carnico",
        "precio": 9990,
        "unidad": "kg",
        "stock": 15.0,
        "sustituto_id": None,
        "descripcion": "Corte vacuno versátil de gran sabor parrillero. Sustituto oficial de alto rendimiento ante quiebre de stock de cortes premium.",
        "imagen_url": make_svg("#991b1b", "#dc2626", ICON_STEAK, "Sobrecostilla Vacuno", "Tradición Ganadera · Sustituto Oficial")
    },
    {
        "id": "prod_03",
        "nombre": "Chorizo Parrillero Artesanal",
        "marca": "Embutidos Don Juan",
        "categoria": "carnico",
        "precio": 4990,
        "unidad": "pack",
        "stock": 20.0,
        "sustituto_id": None,
        "descripcion": "Pack de 5 chorizos artesanales aliñados al estilo campestre chileno. Indispensable para los clásicos choripanes con pebre.",
        "imagen_url": make_svg("#9a3412", "#ea580c", ICON_SAUSAGE, "Chorizo Parrillero", "Pack 5 Unidades · Don Juan")
    },
    {
        "id": "prod_04",
        "nombre": "Hamburguesa de Lentejas / Garbanzos",
        "marca": "GreenParrilla Veggie",
        "categoria": "vegetariano",
        "precio": 3990,
        "unidad": "pack",
        "stock": 10.0,
        "sustituto_id": None,
        "descripcion": "Pack de 4 hamburguesas 100% vegetales ricas en proteína. Textura firme y especiado suave ideal para cocinar a la plancha o rejilla.",
        "imagen_url": make_svg("#14532d", "#15803d", ICON_VEGGIE, "Hamburguesa Legumbres", "100% Veggie · Pack Familiar")
    },
    {
        "id": "prod_05",
        "nombre": "Pimiento Morrón Rojo",
        "marca": "Huerto del Maipo",
        "categoria": "vegetariano",
        "precio": 1200,
        "unidad": "unidad",
        "stock": 30.0,
        "sustituto_id": None,
        "descripcion": "Pimiento fresco de pulpa gruesa y dulce. Perfecto para asar al rescoldo relleno con huevo o queso provolone.",
        "imagen_url": make_svg("#166534", "#16a34a", ICON_PEPPER, "Pimiento Morrón Rojo", "Fresco Huerto del Maipo")
    },
    {
        "id": "prod_06",
        "nombre": "Carbón Vegetal Espino 2.5kg",
        "marca": "Fuego Noble",
        "categoria": "carbon",
        "precio": 3500,
        "unidad": "bolsa",
        "stock": 12.0,
        "sustituto_id": None,
        "descripcion": "Bolsa de 2.5 kg de carbón vegetal seleccionado. Brasa constante, encendido parejo y duración prolongada para asados familiares.",
        "imagen_url": make_svg("#1f2937", "#374151", ICON_CHARCOAL, "Carbón Espino 2.5kg", "Brasa Constante · Fuego Noble")
    },
    {
        "id": "prod_07",
        "nombre": "Sal Parrillera Gruesa 1kg",
        "marca": "Salinas de Cáhuil",
        "categoria": "sal",
        "precio": 1500,
        "unidad": "bolsa",
        "stock": 25.0,
        "sustituto_id": None,
        "descripcion": "Sal marina gruesa de grano uniforme extraída artesanalmente. Realza los jugos naturales de la carne sin sobre-salar.",
        "imagen_url": make_svg("#334155", "#475569", ICON_SALT, "Sal Parrillera 1kg", "Salinas de Cáhuil · Grano Grueso")
    },
    {
        "id": "prod_08",
        "nombre": "Bebida Gaseosa 2.5L",
        "marca": "Embonor Clásica",
        "categoria": "bebida",
        "precio": 2500,
        "unidad": "botella",
        "stock": 18.0,
        "sustituto_id": None,
        "descripcion": "Botella familiar de 2.5 litros retornable de refresco gaseoso. Máximo rendimiento para compartir con todos los comensales.",
        "imagen_url": make_svg("#0c4a6e", "#0284c7", ICON_DRINK, "Bebida Gaseosa 2.5L", "Formato Familiar Retornable")
    },
    {
        "id": "prod_09",
        "nombre": "Entraña Vacuno Nacional",
        "marca": "Carnes Ñuble",
        "categoria": "carnico",
        "precio": 18990,
        "unidad": "kg",
        "stock": 8.0,
        "sustituto_id": "prod_02",
        "descripcion": "Corte de cocción rápida y sabor supremo. Se cocina a fuego vivo con piel crocante o limpia a gusto del parrillero.",
        "imagen_url": make_svg("#881337", "#be123c", ICON_STEAK, "Entraña Vacuno", "Carnes Ñuble · Cocción Rápida")
    },
    {
        "id": "prod_10",
        "nombre": "Punta Picana Vacuno",
        "marca": "Pampa Mía",
        "categoria": "carnico",
        "precio": 12990,
        "unidad": "kg",
        "stock": 10.0,
        "sustituto_id": "prod_02",
        "descripcion": "Corte triangular con capa de grasa exterior que protege la carne y concentra los aromas durante asados prolongados.",
        "imagen_url": make_svg("#7f1d1d", "#991b1b", ICON_STEAK, "Punta Picana Vacuno", "Pampa Mía · Corte Magro")
    },
    {
        "id": "prod_11",
        "nombre": "Longaniza Tradicional de Chillán",
        "marca": "Don Teo Artesanal",
        "categoria": "carnico",
        "precio": 5490,
        "unidad": "pack",
        "stock": 15.0,
        "sustituto_id": "prod_03",
        "descripcion": "Pack de 5 longanizas ahumadas con madera nativa y aliño criollo con orégano y comino característico del Valle de Ñuble.",
        "imagen_url": make_svg("#7c2d12", "#c2410c", ICON_SAUSAGE, "Longaniza de Chillán", "Ahumado Nativo · Pack 5 u.")
    },
    {
        "id": "prod_12",
        "nombre": "Prietas Artesanales con Nuez",
        "marca": "Tradición Sureña",
        "categoria": "carnico",
        "precio": 4290,
        "unidad": "pack",
        "stock": 12.0,
        "sustituto_id": None,
        "descripcion": "Pack de 4 unidades aliñadas al punto con cebolla sofrita y nueces del Valle de Aconcagua. Textura cremosa inigualable.",
        "imagen_url": make_svg("#451a03", "#78350f", ICON_SAUSAGE, "Prietas con Nuez", "Receta Sureña · Pack 4 u.")
    },
    {
        "id": "prod_13",
        "nombre": "Queso Provolone Hilado para Parrilla",
        "marca": "Santa Rosa",
        "categoria": "vegetariano",
        "precio": 3990,
        "unidad": "unidad",
        "stock": 20.0,
        "sustituto_id": None,
        "descripcion": "Rodaja de 200g de provolone seleccionado. Se dora directamente sobre la parrilla hasta formar una costra dorada crocante.",
        "imagen_url": make_svg("#854d0e", "#ca8a04", ICON_CHEESE, "Queso Provolone", "Especial Parrilla · 200g")
    },
    {
        "id": "prod_14",
        "nombre": "Champiñones Portobello Gigantes",
        "marca": "Fungi Del Valle",
        "categoria": "vegetariano",
        "precio": 2490,
        "unidad": "bandeja",
        "stock": 18.0,
        "sustituto_id": "prod_05",
        "descripcion": "Bandeja de 300g con 4 unidades grandes. Ideales para rellenar con queso azul, espinaca o mantequilla de hierbas.",
        "imagen_url": make_svg("#14532d", "#166534", ICON_VEGGIE, "Champiñones Portobello", "Bandeja 300g · Para Rellenar")
    },
    {
        "id": "prod_15",
        "nombre": "Choclos Dulces Selección",
        "marca": "AgroFresco Central",
        "categoria": "vegetariano",
        "precio": 1990,
        "unidad": "malla",
        "stock": 25.0,
        "sustituto_id": None,
        "descripcion": "Malla de 3 unidades tiernas y dulces. Aptos para asar enteros en su chala o pincelados con mantequilla con sal.",
        "imagen_url": make_svg("#713f12", "#a16207", ICON_CHEESE, "Choclos Dulces", "Malla 3 Unidades · Frescos")
    },
    {
        "id": "prod_16",
        "nombre": "Carbón Quebracho Blanco 4kg",
        "marca": "Fuego Sureño Premium",
        "categoria": "carbon",
        "precio": 5990,
        "unidad": "bolsa",
        "stock": 15.0,
        "sustituto_id": "prod_06",
        "descripcion": "Carbón denso de quebracho blanco de altísimo poder calórico. Genera brasas incandescentes de más de 3 horas de duración.",
        "imagen_url": make_svg("#111827", "#1f2937", ICON_CHARCOAL, "Carbón Quebracho 4kg", "Alta Duración · Fuego Sureño")
    },
    {
        "id": "prod_17",
        "nombre": "Iniciador de Fuego Ecológico 24u",
        "marca": "PyroEco Chile",
        "categoria": "carbon",
        "precio": 1990,
        "unidad": "caja",
        "stock": 30.0,
        "sustituto_id": None,
        "descripcion": "Bloques ecológicos de viruta y cera vegetal prensada. Encienden sin humo negro ni olores que alteren el sabor de los alimentos.",
        "imagen_url": make_svg("#7c2d12", "#9a3412", ICON_CHARCOAL, "Iniciador Ecológico", "24 Bloques · Sin Humo")
    },
    {
        "id": "prod_18",
        "nombre": "Chimichurri Parrillero Artesanal 250ml",
        "marca": "El Quincho Gourmet",
        "categoria": "abarrote",
        "precio": 2990,
        "unidad": "frasco",
        "stock": 22.0,
        "sustituto_id": None,
        "descripcion": "Receta clásica macerada en aceite de oliva con ajo chilote, ají cacho de cabra, perejil y vinagre de manzana.",
        "imagen_url": make_svg("#14532d", "#15803d", ICON_SAUCE, "Chimichurri Artesanal", "Frasco 250ml · El Quincho")
    },
    {
        "id": "prod_19",
        "nombre": "Jugo Natural Naranja Plátano 1.5L",
        "marca": "Guallarauco",
        "categoria": "bebida",
        "precio": 2990,
        "unidad": "botella",
        "stock": 20.0,
        "sustituto_id": "prod_08",
        "descripcion": "Jugo 100% fruta natural prensada en frío sin azúcar añadida ni conservantes artificiales. Envase familiar de 1.5L.",
        "imagen_url": make_svg("#c2410c", "#ea580c", ICON_DRINK, "Jugo Natural 1.5L", "100% Fruta · Sin Azúcar")
    },
    {
        "id": "prod_20",
        "nombre": "Agua Mineral con Gas 1.6L",
        "marca": "Vital Manantial",
        "categoria": "bebida",
        "precio": 1490,
        "unidad": "botella",
        "stock": 35.0,
        "sustituto_id": "prod_08",
        "descripcion": "Agua de vertiente cordillerana con burbuja fina y gasificación refrescante, ideal para acompañar cortes a la parrilla.",
        "imagen_url": make_svg("#1e3a8a", "#2563eb", ICON_DRINK, "Agua Mineral 1.6L", "Con Gas · Manantial Vital")
    },
    {
        "id": "prod_21",
        "nombre": "Costillar de Cerdo Ahumado",
        "marca": "Agrosuper Selección",
        "categoria": "carnico",
        "precio": 8990,
        "unidad": "kg",
        "stock": 12.0,
        "sustituto_id": "prod_02",
        "descripcion": "Costillar de cerdo jugoso ideal para cocción lenta con salsa BBQ o limón y orégano.",
        "imagen_url": make_svg("#991b1b", "#b91c1c", ICON_STEAK, "Costillar de Cerdo", "Agrosuper · Jugoso a la Brasa")
    },
    {
        "id": "prod_22",
        "nombre": "Pechuga de Pollo Deshuesada",
        "marca": "Ariztía",
        "categoria": "carnico",
        "precio": 5490,
        "unidad": "kg",
        "stock": 14.0,
        "sustituto_id": None,
        "descripcion": "Pechuga fresca sin hueso ideal para brochetas parrilleras y menú liviano.",
        "imagen_url": make_svg("#9a3412", "#c2410c", ICON_STEAK, "Pechuga Deshuesada", "Ariztía · Ideal Brochetas")
    },
    {
        "id": "prod_23",
        "nombre": "Pebre Chileno Artesanal 300g",
        "marca": "El Quincho Gourmet",
        "categoria": "abarrote",
        "precio": 2290,
        "unidad": "frasco",
        "stock": 20.0,
        "sustituto_id": None,
        "descripcion": "Pebre fresco con tomate, cilantro, cebolla morada, ajo y ají verde picado fino.",
        "imagen_url": make_svg("#166534", "#15803d", ICON_SAUCE, "Pebre Artesanal 300g", "Clásico Chileno · Listo para Servir")
    },
    {
        "id": "prod_24",
        "nombre": "Cerveza Sin Alcohol 0.0% Pack 6u",
        "marca": "Kunstmann Valdivia",
        "categoria": "bebida",
        "precio": 5990,
        "unidad": "pack",
        "stock": 16.0,
        "sustituto_id": "prod_08",
        "descripcion": "Pack de 6 botellas de cerveza artesanal 0.0% alcohol elaborada en Valdivia.",
        "imagen_url": make_svg("#0f172a", "#1e293b", ICON_DRINK, "Cerveza 0.0% Pack 6u", "Kunstmann · Sin Alcohol")
    }
]

catalogo_completo = {
    "tienda": "Parrilleros UTEM - Tienda Oficial Retail",
    "moneda": "CLP",
    "productos": productos_24
}

for r in [os.path.join(REPO_DIR, 'data/catalogo_tienda.json'), os.path.join(REPO_DIR, 'catalogo_tienda.json')]:
    with open(r, 'w', encoding='utf-8') as f:
        json.dump(catalogo_completo, f, indent=2, ensure_ascii=False)
    print(f"Catálogo actualizado en: {r} ({len(productos_24)} productos)")
