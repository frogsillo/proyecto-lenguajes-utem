"""
SERVIDOR WEB DE COMERCIO ELECTRÓNICO - ETAPA 1 Y 2 (UTEM)
Plataforma: Supermercado Parrillero Retail (Inspirado en Jumbo.cl)
Asignatura: Lenguajes de Programación (Semestre 2-2026)

Este script levanta una tienda de comercio electrónico completa, responsiva y demostrable
desplegable de forma local o en la nube gratuita (Render.com / Railway).

Cobertura integral de la Pauta UTEM:
- MÍNIMO: Catálogo (20 SKUs), Carrito, Checkout, Pasarela Sandbox Multimétodo, Identidad Visual.
- RECOMENDADO: Cuentas/Guest Checkout + Puntos, Wishlist, Reseñas Verificadas, Cupones/Gift Cards,
  Backend Admin (Inventario, Pedidos/Tracking/RMA Postventa, Promociones).
- REFERENCIAL: Panel de Analítica (KPIs + GA4), Roles (Admin/Bodega/Soporte), Seguridad (SSL/PCI-DSS/GDPR),
  Integraciones (ERP, CRM, Email Marketing) y SEO (/sitemap.xml + Meta Tags).
- ETAPA 2: Asistente 'Armar Asado Inteligente (IA)' conectado en vivo a los 3 paradigmas Python.
"""

import os
import sys
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

DIRECTORIO_RAIZ = os.path.abspath(os.path.dirname(__file__))
sys.path.append(DIRECTORIO_RAIZ)

from src.imperativo.carrito_imperativo import procesar_carrito_imperativo
from src.poo.carrito_poo import procesar_carrito_poo
from src.funcional.carrito_funcional import procesar_carrito_funcional
from src.utils.database import (
    inicializar_db,
    obtener_catalogo_db,
    obtener_pedidos_db,
    actualizar_stocks_db,
    procesar_compra_db,
    actualizar_pedido_db,
)

RUTA_CATALOGO = os.path.join(DIRECTORIO_RAIZ, "catalogo_tienda.json")
if not os.path.exists(RUTA_CATALOGO):
    RUTA_CATALOGO = os.path.join(DIRECTORIO_RAIZ, "data", "catalogo_tienda.json")

RUTA_SHOPIFY_CSV = os.path.join(DIRECTORIO_RAIZ, "data", "catalogo_shopify.csv")


def cargar_catalogo():
    return obtener_catalogo_db()


HTML_TIENDA = r"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Parrilleros UTEM: Supermercado online especialista en cortes vacunos, carbón, embutidos y asistente inteligente IA para armar tu asado en Chile.">
    <meta name="keywords" content="asado, carnes, parrilla, lomo vetado, sobrecostilla, ecommerce, UTEM, carrito inteligente">
    <meta property="og:title" content="Parrilleros UTEM — Supermercado Parrillero Oficial">
    <meta property="og:type" content="website">
    <title>Parrilleros UTEM — Supermercado Parrillero Oficial</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --jumbo-green: #00843D;
            --jumbo-green-dark: #006830;
            --jumbo-green-light: #e6f4ea;
            --primary-red: #c92a2a;
            --dark: #111827;
            --gray-700: #374151;
            --gray-500: #6B7280;
            --gray-200: #E5E7EB;
            --gray-100: #F3F4F6;
            --bg-body: #F4F6F8;
            --card-bg: #FFFFFF;
            --shadow-sm: 0 1px 3px rgba(0,0,0,0.06);
            --shadow-md: 0 4px 12px rgba(0,0,0,0.08);
            --shadow-lg: 0 12px 28px rgba(0,0,0,0.18);
            --radius-md: 10px;
            --radius-lg: 16px;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', system-ui, -apple-system, sans-serif; }
        body { background-color: var(--bg-body); color: var(--dark); line-height: 1.5; padding-bottom: 60px; }

        /* Top Bar */
        .top-bar {
            background-color: var(--jumbo-green-dark);
            color: #ffffff;
            font-size: 0.8rem;
            padding: 7px 24px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            font-weight: 500;
        }
        .top-bar-links { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
        .top-bar a, .top-bar button.link-btn {
            color: #d1fae5;
            text-decoration: underline;
            background: none;
            border: none;
            font-size: 0.8rem;
            cursor: pointer;
            font-weight: 600;
        }
        .engine-badge {
            background-color: rgba(255, 255, 255, 0.16);
            padding: 3px 10px;
            border-radius: 20px;
            font-size: 0.76rem;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }
        .engine-dot { width: 8px; height: 8px; background-color: #34d399; border-radius: 50%; box-shadow: 0 0 6px #34d399; }

        /* Header Sticky */
        header {
            background: #ffffff;
            border-bottom: 1px solid var(--gray-200);
            position: sticky;
            top: 0;
            z-index: 90;
            box-shadow: var(--shadow-sm);
        }
        .header-content {
            max-width: 1320px;
            margin: 0 auto;
            padding: 12px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 10px;
            text-decoration: none;
            color: var(--dark);
            flex-shrink: 0;
        }
        .brand-logo {
            width: 42px;
            height: 42px;
            background: linear-gradient(135deg, var(--jumbo-green), #047857);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 800;
            font-size: 1.25rem;
            box-shadow: 0 3px 8px rgba(0, 132, 61, 0.25);
        }
        .brand-text h1 { font-size: 1.18rem; font-weight: 800; letter-spacing: -0.02em; color: var(--dark); }
        .brand-text p { font-size: 0.72rem; color: var(--jumbo-green); font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; }

        /* Search Bar */
        .search-container { flex: 1; max-width: 440px; position: relative; }
        .search-input {
            width: 100%;
            padding: 10px 16px 10px 38px;
            background-color: var(--gray-100);
            border: 1px solid transparent;
            border-radius: 24px;
            font-size: 0.9rem;
            outline: none;
            transition: all 0.2s ease;
        }
        .search-input:focus {
            background-color: #ffffff;
            border-color: var(--jumbo-green);
            box-shadow: 0 0 0 3px rgba(0, 132, 61, 0.15);
        }
        .search-icon { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); color: var(--gray-500); font-size: 0.95rem; }

        /* Header Actions */
        .header-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
        .btn-account {
            background: var(--gray-100);
            color: var(--dark);
            border: 1px solid var(--gray-200);
            padding: 9px 14px;
            border-radius: 24px;
            font-weight: 600;
            font-size: 0.85rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .btn-account:hover { background: #e5e7eb; }
        .btn-ia {
            background: linear-gradient(135deg, #c92a2a, #e03131);
            color: white;
            border: none;
            padding: 9px 16px;
            border-radius: 24px;
            font-weight: 700;
            font-size: 0.86rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
            box-shadow: 0 4px 12px rgba(201, 42, 42, 0.28);
        }
        .btn-ia:hover { transform: translateY(-1px); }
        .btn-cart {
            background-color: var(--jumbo-green);
            color: white;
            border: none;
            padding: 9px 16px;
            border-radius: 24px;
            font-weight: 700;
            font-size: 0.86rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .btn-cart:hover { background-color: var(--jumbo-green-dark); }
        .cart-badge {
            background-color: #ffffff;
            color: var(--jumbo-green-dark);
            border-radius: 50%;
            width: 20px;
            height: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.76rem;
            font-weight: 800;
        }

        /* Promo Banner Strip */
        .promo-strip {
            background: #fef3c7;
            color: #92400e;
            text-align: center;
            padding: 7px 16px;
            font-size: 0.84rem;
            font-weight: 600;
            border-bottom: 1px solid #fde68a;
        }
        .promo-code {
            background: #92400e;
            color: #ffffff;
            padding: 1px 7px;
            border-radius: 4px;
            font-family: monospace;
            font-size: 0.82rem;
            margin: 0 4px;
        }

        /* Hero Banner */
        .hero {
            background: radial-gradient(circle at 80% 30%, rgba(201, 42, 42, 0.35), transparent 50%),
                        linear-gradient(135deg, #0f172a 0%, #1e293b 55%, #064e3b 100%);
            color: white;
            padding: 44px 24px;
            border-bottom: 3px solid var(--jumbo-green);
        }
        .hero-inner { max-width: 1320px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 24px; }
        .hero-text { max-width: 720px; }
        .hero-tag {
            background-color: rgba(255, 255, 255, 0.16);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            display: inline-block;
            margin-bottom: 10px;
            color: #d1fae5;
        }
        .hero-text h2 { font-size: 2.1rem; font-weight: 800; line-height: 1.2; margin-bottom: 10px; }
        .hero-text p { font-size: 1rem; color: #e5e7eb; margin-bottom: 18px; }
        .hero-btns { display: flex; gap: 12px; flex-wrap: wrap; }
        .btn-hero-primary {
            background-color: #c92a2a; color: white; border: none; padding: 11px 20px;
            border-radius: 8px; font-weight: 700; font-size: 0.92rem; cursor: pointer;
        }
        .btn-hero-secondary {
            background-color: transparent; color: white; border: 2px solid white; padding: 9px 18px;
            border-radius: 8px; font-weight: 700; font-size: 0.92rem; cursor: pointer; text-decoration: none;
        }

        /* Main & Controls */
        .main-container { max-width: 1320px; margin: 26px auto; padding: 0 24px; }
        .controls-bar {
            display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px;
            margin-bottom: 22px; background: white; padding: 14px 18px; border-radius: var(--radius-md); box-shadow: var(--shadow-sm);
        }
        .category-pills { display: flex; gap: 8px; flex-wrap: wrap; }
        .cat-pill {
            background: var(--gray-100); border: none; padding: 7px 14px; border-radius: 20px;
            font-size: 0.85rem; font-weight: 600; color: var(--gray-700); cursor: pointer;
        }
        .cat-pill:hover { background: #e5e7eb; }
        .cat-pill.active { background: var(--jumbo-green); color: white; }
        .sort-select {
            padding: 7px 12px; border-radius: 8px; border: 1px solid var(--gray-200);
            background: white; font-size: 0.85rem; font-weight: 500; outline: none;
        }

        /* Product Grid */
        .products-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(265px, 1fr)); gap: 20px; }
        .product-card {
            background: white; border-radius: var(--radius-md); border: 1px solid var(--gray-200);
            overflow: hidden; box-shadow: var(--shadow-sm); display: flex; flex-direction: column;
            transition: transform 0.15s, box-shadow 0.15s;
        }
        .product-card:hover { transform: translateY(-3px); box-shadow: var(--shadow-md); }
        .card-img-wrap { position: relative; width: 100%; height: 190px; background: #f3f4f6; overflow: hidden; }
        .card-img { width: 100%; height: 100%; object-fit: cover; }
        .badge-stock {
            position: absolute; top: 10px; left: 10px; background: #ef4444; color: white;
            font-size: 0.7rem; font-weight: 700; padding: 3px 8px; border-radius: 4px; text-transform: uppercase;
        }
        .badge-combo {
            position: absolute; top: 10px; right: 10px; background: var(--jumbo-green); color: white;
            font-size: 0.7rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
        }
        .btn-wish {
            position: absolute; bottom: 10px; right: 10px; background: rgba(255,255,255,0.92);
            border: 1px solid var(--gray-200); border-radius: 50%; width: 32px; height: 32px;
            display: flex; align-items: center; justify-content: center; cursor: pointer; font-size: 1rem;
        }

        .card-body { padding: 15px; display: flex; flex-direction: column; flex: 1; }
        .card-meta-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }
        .card-brand { font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: var(--gray-500); }
        .card-rating { font-size: 0.76rem; font-weight: 700; color: #d97706; }
        .card-title { font-size: 0.96rem; font-weight: 700; color: var(--dark); margin-bottom: 8px; line-height: 1.3; min-height: 2.6em; }
        .card-price-box { margin-top: auto; margin-bottom: 12px; display: flex; align-items: baseline; gap: 6px; }
        .card-price { font-size: 1.3rem; font-weight: 800; color: var(--dark); }
        .card-unit { font-size: 0.82rem; color: var(--gray-500); }
        .card-actions { display: flex; gap: 8px; }
        .btn-detail {
            background: var(--gray-100); border: none; padding: 8px 11px; border-radius: 6px;
            font-size: 0.82rem; font-weight: 600; color: var(--gray-700); cursor: pointer;
        }
        .btn-add {
            flex: 1; background: var(--jumbo-green); color: white; border: none; padding: 8px 12px;
            border-radius: 6px; font-size: 0.85rem; font-weight: 700; cursor: pointer;
        }
        .btn-add:hover { background: var(--jumbo-green-dark); }
        .qty-stepper {
            display: flex; align-items: center; justify-content: space-between;
            background: var(--jumbo-green-light); border: 1px solid var(--jumbo-green);
            border-radius: 6px; padding: 2px 4px; flex: 1;
        }
        .btn-step {
            background: white; border: 1px solid var(--jumbo-green); color: var(--jumbo-green-dark);
            width: 26px; height: 26px; border-radius: 4px; font-weight: 800; cursor: pointer;
        }
        .step-val { font-weight: 700; color: var(--jumbo-green-dark); font-size: 0.88rem; }

        /* Cart Drawer */
        .drawer-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); z-index: 100; display: none; }
        .cart-drawer {
            position: fixed; top: 0; right: -460px; width: 100%; max-width: 450px; height: 100%;
            background: white; z-index: 101; box-shadow: var(--shadow-lg);
            display: flex; flex-direction: column; transition: right 0.25s ease-out;
        }
        .cart-drawer.open { right: 0; }
        .drawer-header { padding: 18px 20px; border-bottom: 1px solid var(--gray-200); display: flex; justify-content: space-between; align-items: center; }
        .drawer-items { flex: 1; overflow-y: auto; padding: 18px 20px; display: flex; flex-direction: column; gap: 14px; }
        .cart-item-row { display: flex; gap: 12px; align-items: center; padding-bottom: 12px; border-bottom: 1px solid var(--gray-100); }
        .cart-item-img { width: 52px; height: 52px; object-fit: cover; border-radius: 6px; }
        .cart-item-info { flex: 1; }
        .cart-item-name { font-weight: 700; font-size: 0.88rem; }
        .cart-item-price { font-size: 0.8rem; color: var(--gray-500); }
        .cart-item-sub { font-weight: 800; font-size: 0.9rem; margin-top: 2px; }
        .drawer-footer { padding: 16px 20px; background: var(--gray-100); border-top: 1px solid var(--gray-200); }
        .coupon-box { display: flex; gap: 6px; margin-bottom: 12px; }
        .coupon-input { flex: 1; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.85rem; text-transform: uppercase; }
        .btn-coupon { background: var(--dark); color: white; border: none; padding: 8px 12px; border-radius: 6px; font-size: 0.82rem; font-weight: 700; cursor: pointer; }
        .summary-row { display: flex; justify-content: space-between; font-size: 0.88rem; margin-bottom: 6px; color: var(--gray-700); }
        .summary-row.discount { color: var(--jumbo-green); font-weight: 700; }
        .summary-row.total { font-size: 1.2rem; font-weight: 800; color: var(--dark); margin-top: 8px; padding-top: 8px; border-top: 2px dashed #cbd5e1; }
        .btn-checkout {
            width: 100%; background: var(--jumbo-green); color: white; border: none; padding: 13px;
            border-radius: 8px; font-weight: 800; font-size: 0.96rem; cursor: pointer; margin-top: 10px;
        }
        .btn-checkout:hover { background: var(--jumbo-green-dark); }

        /* Modals */
        .modal {
            position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.6); backdrop-filter: blur(4px);
            z-index: 120; display: none; align-items: center; justify-content: center; padding: 16px;
        }
        .modal-content {
            background: white; width: 100%; max-width: 680px; border-radius: var(--radius-lg);
            overflow: hidden; box-shadow: var(--shadow-lg); display: flex; flex-direction: column; max-height: 92vh;
        }
        .modal-content.wide { max-width: 960px; }
        .modal-header {
            padding: 16px 22px; background: var(--gray-100); border-bottom: 1px solid var(--gray-200);
            display: flex; justify-content: space-between; align-items: center;
        }
        .modal-body { padding: 22px; overflow-y: auto; }
        .btn-close { background: none; border: none; font-size: 1.5rem; cursor: pointer; color: var(--gray-500); }

        /* Forms & Tabs */
        .tabs-nav { display: flex; gap: 6px; border-bottom: 2px solid var(--gray-200); margin-bottom: 18px; flex-wrap: wrap; }
        .tab-btn {
            background: none; border: none; padding: 10px 14px; font-size: 0.88rem; font-weight: 700;
            color: var(--gray-500); cursor: pointer; border-bottom: 2px solid transparent; margin-bottom: -2px;
        }
        .tab-btn.active { color: var(--jumbo-green); border-bottom-color: var(--jumbo-green); }
        .form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
        .form-group { display: flex; flex-direction: column; gap: 5px; margin-bottom: 12px; }
        .form-group label { font-weight: 600; font-size: 0.84rem; color: var(--gray-700); }
        .form-input, .form-select { padding: 9px 12px; border: 1px solid var(--gray-200); border-radius: 8px; font-size: 0.9rem; outline: none; }
        .alert-box {
            background: #fffbeb; border-left: 4px solid #f59e0b; padding: 10px 14px;
            border-radius: 6px; font-size: 0.85rem; color: #92400e; margin: 10px 0;
        }
        .alert-box.success { background: #ecfdf5; border-color: var(--jumbo-green); color: #065f46; }
        .data-table { width: 100%; border-collapse: collapse; font-size: 0.84rem; margin-top: 10px; }
        .data-table th, .data-table td { padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: left; }
        .data-table th { background: #f8fafc; font-weight: 700; color: var(--gray-700); }
        .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin-bottom: 18px; }
        .kpi-card { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px; }
        .kpi-val { font-size: 1.4rem; font-weight: 800; color: var(--jumbo-green); }
        .kpi-lbl { font-size: 0.78rem; color: var(--gray-500); font-weight: 600; }

        /* Footer & Trust Seals */
        footer {
            background: #111827; color: #d1d5db; padding: 36px 24px; margin-top: 50px; font-size: 0.85rem;
        }
        .footer-inner {
            max-width: 1320px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 24px;
        }
        .footer-title { color: white; font-weight: 700; margin-bottom: 10px; font-size: 0.95rem; }
        .trust-pills { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
        .trust-pill { background: #1f2937; border: 1px solid #374151; padding: 4px 10px; border-radius: 6px; font-size: 0.76rem; color: #34d399; font-weight: 600; }

        @media (max-width: 768px) {
            .header-content { flex-direction: column; align-items: stretch; }
            .form-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

    <!-- Top Bar -->
    <div class="top-bar">
        <div class="top-bar-links">
            <span>🚚 Despacho RM · Retiro Campus Macul UTEM</span>
            <a href="/api/export/shopify.csv" target="_blank">📥 Exportar Shopify CSV</a>
            <a href="/sitemap.xml" target="_blank">🌐 SEO Sitemap.xml</a>
            <button class="link-btn" onclick="abrirModalAdmin()">⚙️ Panel Admin / Bodega (Backend)</button>
        </div>
        <div class="engine-badge">
            <span class="engine-dot"></span>
            <span>🔒 SSL/TLS & PCI-DSS Sandbox · Motor Python 3.12</span>
        </div>
    </div>

    <!-- Header Sticky -->
    <header>
        <div class="header-content">
            <a href="/" class="brand">
                <div class="brand-logo">P</div>
                <div class="brand-text">
                    <h1>Parrilleros UTEM</h1>
                    <p>Supermercado del Asado</p>
                </div>
            </a>

            <div class="search-container">
                <span class="search-icon">🔍</span>
                <input type="text" id="searchInput" class="search-input" placeholder="Buscar corte, carbón, marca o categoría..." onkeyup="filtrarCatalogo()">
            </div>

            <div class="header-actions">
                <button class="btn-account" id="btnAccount" onclick="abrirModalCuenta()">
                    <span>👤 Ingresar / Mi Cuenta</span>
                </button>
                <button class="btn-ia" onclick="abrirModalIA()">
                    <span>🔥 Armar Asado IA</span>
                </button>
                <button class="btn-cart" onclick="toggleCartDrawer()">
                    <span>🛒</span>
                    <span id="cartCountBadge" class="cart-badge">0</span>
                    <span id="cartTotalHeader">$0</span>
                </button>
            </div>
        </div>
    </header>

    <!-- Marketing & Promotions Strip -->
    <div class="promo-strip">
        🎉 Promoción Vigente: Regístrate gratis y obtén <strong>10% DCTO adicional</strong> con el cupón <span class="promo-code">BIENVENIDA10</span> · Envío gratis sobre $50.000 o usando <span class="promo-code">ENVIOGRATIS</span>
    </div>

    <!-- Hero Banner -->
    <section class="hero">
        <div class="hero-inner">
            <div class="hero-text">
                <span class="hero-tag">Etapa 1 & Etapa 2 · E-commerce Multiparadigma UTEM</span>
                <h2>El Mejor Asado Empieza Aquí</h2>
                <p>Cortes vacunos seleccionados, carbón vegetal de espino, alternativas veganas y nuestra integración aditiva con IA en Python (Imperativo, POO y Funcional) para armar tu evento en segundos.</p>
                <div class="hero-btns">
                    <button class="btn-hero-primary" onclick="abrirModalIA()">⚡ Armar Asado Automático con IA</button>
                    <a href="#catalogoSeccion" class="btn-hero-secondary">Explorar 40 Productos</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Main Catalog -->
    <main class="main-container" id="catalogoSeccion">
        <div class="controls-bar">
            <div class="category-pills">
                <button class="cat-pill active" onclick="filtrarCategoria('todos', this)">Todos (40)</button>
                <button class="cat-pill" onclick="filtrarCategoria('carnico', this)">Carnes & Embutidos</button>
                <button class="cat-pill" onclick="filtrarCategoria('vegetariano', this)">Vegetariano</button>
                <button class="cat-pill" onclick="filtrarCategoria('carbon', this)">Carbón & Fuego</button>
                <button class="cat-pill" onclick="filtrarCategoria('sal', this)">Sales & Abarrotes</button>
                <button class="cat-pill" onclick="filtrarCategoria('bebida', this)">Bebidas & Jugos</button>
            </div>
            <div>
                <select id="sortSelect" class="sort-select" onchange="filtrarCatalogo()">
                    <option value="relevancia">Ordenar por: Relevancia</option>
                    <option value="menor-precio">Menor precio</option>
                    <option value="mayor-precio">Mayor precio</option>
                    <option value="nombre">Nombre A-Z</option>
                </select>
            </div>
        </div>

        <div class="products-grid" id="productsGrid"></div>
    </main>

    <!-- Footer Referencial & Seguridad -->
    <footer>
        <div class="footer-inner">
            <div>
                <div class="footer-title">Parrilleros UTEM S.A.</div>
                <p>Proyecto académico de Ingeniería en Informática — Asignatura Lenguajes de Programación (Semestre 2-2026).</p>
                <div class="trust-pills">
                    <span class="trust-pill">🔒 SSL/TLS 1.3</span>
                    <span class="trust-pill">🛡️ PCI-DSS Sandbox</span>
                    <span class="trust-pill">📜 GDPR / Ley 19.628</span>
                </div>
            </div>
            <div>
                <div class="footer-title">Medios de Pago (Modo Prueba)</div>
                <p>• Tarjetas Crédito / Débito (Webpay Sandbox)<br>• Transferencia Bancaria Electrónica<br>• Google Pay / Apple Pay / PayPal<br>• Compra como Invitado o con Cuenta</p>
            </div>
            <div>
                <div class="footer-title">Servicio al Cliente y Postventa</div>
                <p>• Seguimiento de envíos (Chilexpress / Starken)<br>• Gestión de Devoluciones y Reembolsos (RMA)<br>• Cupones: <strong>BIENVENIDA10</strong> · <strong>UTEM2026</strong></p>
            </div>
        </div>
    </footer>

    <!-- Cart Drawer -->
    <div id="drawerOverlay" class="drawer-overlay" onclick="toggleCartDrawer()"></div>
    <aside id="cartDrawer" class="cart-drawer">
        <div class="drawer-header">
            <h3 style="font-size: 1.15rem; font-weight: 800;">Tu Carrito de Compras</h3>
            <button class="btn-close" onclick="toggleCartDrawer()">&times;</button>
        </div>
        <div class="drawer-items" id="cartDrawerItems"></div>
        <div class="drawer-footer">
            <div class="coupon-box">
                <input type="text" id="couponInput" class="coupon-input" placeholder="Cupón (ej: BIENVENIDA10, UTEM2026)">
                <button class="btn-coupon" onclick="aplicarCupon()">Aplicar</button>
            </div>
            <div id="couponStatusMsg" style="font-size: 0.78rem; margin-bottom: 8px;"></div>

            <div class="summary-row"><span>Subtotal Neto (IVA inc.):</span><span id="drawerSubtotal">$0 CLP</span></div>
            <div class="summary-row discount" id="rowComboDiscount" style="display: none;"><span>Combo Parrillero (-10%):</span><span id="drawerDiscount">-$0 CLP</span></div>
            <div class="summary-row discount" id="rowCouponDiscount" style="display: none;"><span id="couponLabel">Cupón Aplicado:</span><span id="drawerCouponDiscount">-$0 CLP</span></div>
            <div class="summary-row"><span>Despacho Estimado:</span><span id="drawerShipping">$0 CLP</span></div>
            <div class="summary-row total"><span>TOTAL A PAGAR:</span><span id="drawerTotal">$0 CLP</span></div>
            <button class="btn-checkout" onclick="abrirModalCheckout()">Finalizar Compra / Checkout ➔</button>
        </div>
    </aside>

    <!-- Modal Producto + Reseñas -->
    <div id="modalProducto" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3 style="font-size: 1.15rem; font-weight: 800;">Ficha Técnica y Reseñas Verificadas</h3>
                <button class="btn-close" onclick="cerrarModal('modalProducto')">&times;</button>
            </div>
            <div class="modal-body" id="modalProdBody"></div>
        </div>
    </div>

    <!-- Modal Asistente IA (Etapa 2) -->
    <div id="modalIA" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <div>
                    <h3 style="font-size: 1.2rem; font-weight: 800; color: #c92a2a;">🔥 Carrito Evento Especial (Backend Python)</h3>
                    <p style="font-size: 0.78rem; color: var(--gray-500);">Ejecuta en tiempo real el paradigma que selecciones vía POST /api/carrito-evento.</p>
                </div>
                <button class="btn-close" onclick="cerrarModal('modalIA')">&times;</button>
            </div>
            <div class="modal-body">
                <form onsubmit="procesarAsadoIA(event)">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Adultos Comensales (350g c/u):</label>
                            <input type="number" id="iaAdultos" class="form-input" value="10" min="1" required>
                        </div>
                        <div class="form-group">
                            <label>Niños Comensales (150g c/u):</label>
                            <input type="number" id="iaNinos" class="form-input" value="4" min="0" required>
                        </div>
                        <div class="form-group">
                            <label>Vegetarianos:</label>
                            <input type="number" id="iaVegetarianos" class="form-input" value="2" min="0" required>
                        </div>
                        <div class="form-group">
                            <label>Presupuesto Máximo (CLP):</label>
                            <input type="number" id="iaPresupuesto" class="form-input" value="120000" min="10000" step="1000" required>
                        </div>
                        <div class="form-group">
                            <label>Corte Preferido:</label>
                            <select id="iaCorte" class="form-select">
                                <option value="prod_01">Lomo Vetado ($14.990 - Stock Crítico 3.0 kg)</option>
                                <option value="prod_02">Sobrecostilla ($9.990 - Stock 15.0 kg)</option>
                                <option value="prod_09">Entraña Vacuno ($18.990 - Stock 8.0 kg)</option>
                                <option value="prod_10">Punta Picana ($12.990 - Stock 10.0 kg)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Paradigma Backend Python:</label>
                            <select id="iaParadigma" class="form-select">
                                <option value="imperativo">1. Imperativo (Secuencial / Mutable)</option>
                                <option value="poo" selected>2. Orientado a Objetos (Patrón Strategy)</option>
                                <option value="funcional">3. Funcional (Tuplas Puras / Reduce)</option>
                            </select>
                        </div>
                    </div>
                    <button type="submit" class="btn-checkout" style="background: #c92a2a;">⚡ Calcular Propuesta con Python</button>
                </form>
                <div id="resultadoIABox" style="display: none; margin-top: 16px;"></div>
            </div>
        </div>
    </div>

    <!-- Modal Cuenta de Usuario (Login / Registro / Wishlist / Pedidos / Postventa RMA) -->
    <div id="modalCuenta" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3 style="font-size: 1.15rem; font-weight: 800;">👤 Gestión de Cuenta y Postventa</h3>
                <button class="btn-close" onclick="cerrarModal('modalCuenta')">&times;</button>
            </div>
            <div class="modal-body" id="modalCuentaBody"></div>
        </div>
    </div>

    <!-- Modal Checkout Multimétodo Sandbox -->
    <div id="modalCheckout" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3 style="font-size: 1.15rem; font-weight: 800;">💳 Checkout Seguro (Modo de Prueba)</h3>
                <button class="btn-close" onclick="cerrarModal('modalCheckout')">&times;</button>
            </div>
            <div class="modal-body" id="modalCheckoutBody"></div>
        </div>
    </div>

    <!-- Modal Panel Administrativo / Backend Simulado -->
    <div id="modalAdmin" class="modal">
        <div class="modal-content wide">
            <div class="modal-header">
                <div>
                    <h3 style="font-size: 1.2rem; font-weight: 800;">⚙️ Panel de Control Backend (Gestión Operativa)</h3>
                    <p style="font-size: 0.78rem; color: var(--gray-500);">Simulación completa de Inventario, Pedidos/RMA, Analítica GA4, Roles e Integraciones ERP/CRM.</p>
                </div>
                <button class="btn-close" onclick="cerrarModal('modalAdmin')">&times;</button>
            </div>
            <div class="modal-body" id="modalAdminBody"></div>
        </div>
    </div>

    <script>
        // =========================================================================
        // ESTADO GLOBAL DE LA APLICACIÓN (CLIENT-SIDE STOREFRONT + ADMIN SIMULATOR)
        // =========================================================================
        let catalogoProductos = [];
        let carrito = {}; // id -> { producto, cantidad }
        let categoriaActiva = 'todos';
        let cuponActivo = null; // { codigo, tipo, valor, desc }
        let resultadoIAActual = null;

        // Estado de Usuario / Cuenta (estilo Falabella: Invitado o Registrado)
        let usuarioActual = null; // null = Invitado, o { nombre, email, puntos, direcciones }
        let wishlist = new Set(['prod_01', 'prod_09']);

        // Reseñas Verificadas iniciales
        let resenasPorProducto = {
            'prod_01': [
                { autor: 'Carlos M.', estrellas: 5, texto: 'Excelente infiltración de grasa, quedó blandísimo a la parrilla.', fecha: '15/11/2026' },
                { autor: 'Andrea R.', estrellas: 5, texto: 'El sistema sustituyó automáticamente el faltante por sobrecostilla sin problemas.', fecha: '18/11/2026' }
            ],
            'prod_02': [
                { autor: 'Matías G.', estrellas: 5, texto: 'Muy buena relación precio-calidad para asados grandes.', fecha: '12/11/2026' }
            ]
        };

        // Pedidos históricos y Postventa (RMA / Tracking)
        let pedidosTienda = [
            {
                id: 'UTEM-2026-8410',
                fecha: '22/11/2026 18:15',
                cliente: 'Invitado (Guest)',
                metodoPago: 'Tarjeta Crédito Sandbox (3 cuotas)',
                estado: 'Entregado',
                tracking: 'CLX-994821-RM',
                total: 91866,
                rmaEstado: 'Sin solicitudes',
                items: [{ nombre: 'Lomo Vetado Vacuno', cantidad: 3, precio: 14990 }, { nombre: 'Carbón Espino', cantidad: 2, precio: 3500 }]
            },
            {
                id: 'UTEM-2026-8752',
                fecha: '25/11/2026 12:40',
                cliente: 'Estudiante UTEM',
                metodoPago: 'Transferencia Bancaria Sandbox',
                estado: 'En Preparación',
                tracking: 'STK-331094-RM',
                total: 42970,
                rmaEstado: 'Sin solicitudes',
                items: [{ nombre: 'Punta Picana Vacuno', cantidad: 2, precio: 12990 }, { nombre: 'Chorizo Parrillero', cantidad: 3, precio: 4990 }]
            }
        ];

        // Rol actual en el Panel Admin
        let rolAdminActual = 'Administrador';

        function mostrarToastStock(mensaje) {
            let toast = document.getElementById('stockToast');
            if (!toast) {
                toast = document.createElement('div');
                toast.id = 'stockToast';
                toast.style.cssText = 'position:fixed; bottom:24px; left:50%; transform:translateX(-50%); background:#991b1b; color:#fff; padding:12px 20px; border-radius:10px; font-weight:700; font-size:0.9rem; z-index:9999; box-shadow:0 8px 24px rgba(0,0,0,0.28); transition:opacity 0.25s;';
                document.body.appendChild(toast);
            }
            toast.innerText = mensaje;
            toast.style.opacity = '1';
            toast.style.display = 'block';
            clearTimeout(window._toastTimer);
            window._toastTimer = setTimeout(() => { toast.style.opacity = '0'; setTimeout(() => toast.style.display = 'none', 250); }, 2800);
        }

        // =========================================================================
        // 1. CARGA Y RENDERIZADO DE CATÁLOGO (DESDE SQLITE LOCAL)
        // =========================================================================
        async function cargarProductos() {
            try {
                const [resProd, resPed] = await Promise.all([
                    fetch('/api/products'),
                    fetch('/api/orders')
                ]);
                const data = await resProd.json();
                catalogoProductos = data.productos;
                if (resPed.ok) {
                    const dataPed = await resPed.json();
                    if (Array.isArray(dataPed.pedidos)) pedidosTienda = dataPed.pedidos;
                }
                renderizarGrid(catalogoProductos);
            } catch (err) {
                console.error("Error al cargar catálogo:", err);
            }
        }

        function renderizarGrid(productos) {
            const grid = document.getElementById('productsGrid');
            if (!productos || productos.length === 0) {
                grid.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: var(--gray-500); padding: 40px;">No se encontraron productos.</p>';
                return;
            }

            grid.innerHTML = productos.map(p => {
                const enCarrito = carrito[p.id] ? carrito[p.id].cantidad : 0;
                const agotado = p.stock <= 0;
                const stockBadge = agotado
                    ? '<span class="badge-stock" style="background:#111827;">⛔ AGOTADO (0 disp.)</span>'
                    : (p.stock <= 3 ? `<span class="badge-stock">⚠️ Stock Crítico: ${p.stock} ${p.unidad}</span>` : '');
                const comboBadge = ['carnico', 'carbon', 'sal'].includes(p.categoria) ? '<span class="badge-combo">10% Dcto Combo</span>' : '';
                const isWish = wishlist.has(p.id);
                const revs = resenasPorProducto[p.id] || [];
                const ratingTxt = revs.length > 0 ? `★ 5.0 (${revs.length})` : `★ 4.8 (12)`;

                let actionBtn = '';
                if (agotado) {
                    actionBtn = `
                        <button class="btn-detail" onclick="verFicha('${p.id}')">Ver Detalle</button>
                        <button class="btn-add" disabled style="background:#9ca3af; cursor:not-allowed;">Sin Stock</button>
                    `;
                } else if (enCarrito > 0) {
                    const alTope = enCarrito >= p.stock;
                    actionBtn = `
                        <button class="btn-detail" onclick="verFicha('${p.id}')">Detalle</button>
                        <div class="qty-stepper">
                            <button class="btn-step" onclick="modificarCantidad('${p.id}', -1)">-</button>
                            <span class="step-val">${enCarrito} / ${p.stock}</span>
                            <button class="btn-step" ${alTope ? 'disabled style="opacity:0.4; cursor:not-allowed;"' : ''} onclick="modificarCantidad('${p.id}', 1)">+</button>
                        </div>
                    `;
                } else {
                    actionBtn = `
                        <button class="btn-detail" onclick="verFicha('${p.id}')">Ver Detalle</button>
                        <button class="btn-add" onclick="agregarAlCarrito('${p.id}')">+ Agregar</button>
                    `;
                }

                return `
                    <div class="product-card">
                        <div class="card-img-wrap">
                            <img src="${p.imagen_url}" alt="${p.nombre}" class="card-img" onerror="this.src='data:image/svg+xml;utf8,<svg xmlns=\\'http://www.w3.org/2000/svg\\' width=\\'300\\' height=\\'200\\'><rect fill=\\'%23f3f4f6\\' width=\\'300\\' height=\\'200\\'/><text fill=\\'%239ca3af\\' font-family=\\'sans-serif\\' font-size=\\'13\\' x=\\'50%\\' y=\\'50%\\' text-anchor=\\'middle\\'>${p.nombre}</text></svg>'">
                            ${stockBadge}
                            ${comboBadge}
                            <button class="btn-wish" title="Guardar en Wishlist" onclick="toggleWishlist('${p.id}')">${isWish ? '❤️' : '🤍'}</button>
                        </div>
                        <div class="card-body">
                            <div class="card-meta-top">
                                <span class="card-brand">${p.marca || 'Parrilleros UTEM'}</span>
                                <span class="card-rating">${ratingTxt}</span>
                            </div>
                            <h4 class="card-title">${p.nombre}</h4>
                            <div class="card-price-box">
                                <span class="card-price">$${p.precio.toLocaleString('es-CL')}</span>
                                <span class="card-unit">/ ${p.unidad}</span>
                            </div>
                            <div class="card-actions">${actionBtn}</div>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function filtrarCategoria(cat, btn) {
            categoriaActiva = cat;
            document.querySelectorAll('.cat-pill').forEach(b => b.classList.remove('active'));
            if (btn) btn.classList.add('active');
            filtrarCatalogo();
        }

        function filtrarCatalogo() {
            const q = document.getElementById('searchInput').value.toLowerCase().trim();
            let list = catalogoProductos.filter(p => {
                const matchCat = categoriaActiva === 'todos' || p.categoria === categoriaActiva;
                const matchTxt = p.nombre.toLowerCase().includes(q) || (p.marca && p.marca.toLowerCase().includes(q));
                return matchCat && matchTxt;
            });
            const sort = document.getElementById('sortSelect').value;
            if (sort === 'menor-precio') list.sort((a, b) => a.precio - b.precio);
            else if (sort === 'mayor-precio') list.sort((a, b) => b.precio - a.precio);
            else if (sort === 'nombre') list.sort((a, b) => a.nombre.localeCompare(b.nombre));
            renderizarGrid(list);
        }

        function toggleWishlist(id) {
            if (wishlist.has(id)) wishlist.delete(id);
            else wishlist.add(id);
            filtrarCatalogo();
        }

        // =========================================================================
        // 2. FICHA TÉCNICA + RESEÑAS VERIFICADAS
        // =========================================================================
        function verFicha(idProducto) {
            const p = catalogoProductos.find(x => x.id === idProducto);
            if (!p) return;

            let sustitutoHtml = '';
            if (p.sustituto_id) {
                const sub = catalogoProductos.find(x => x.id === p.sustituto_id);
                sustitutoHtml = `<div class="alert-box"><strong>⚠️ Regla de Sustitución Automática:</strong> Si el stock (${p.stock} ${p.unidad}) se agota, se sustituye por <strong>${sub ? sub.nombre : p.sustituto_id}</strong>.</div>`;
            }

            const revs = resenasPorProducto[idProducto] || [
                { autor: 'Comprador Verificado', estrellas: 5, texto: 'Excelente calidad y despacho puntual en Santiago.', fecha: '20/11/2026' }
            ];
            const revsHtml = revs.map(r => `
                <div style="padding: 8px 0; border-bottom: 1px solid #e5e7eb; font-size: 0.84rem;">
                    <div style="display:flex; justify-content:space-between;">
                        <strong>${r.autor} <span style="color:var(--jumbo-green); font-size:0.75rem;">✔ Compra Verificada</span></strong>
                        <span style="color:#d97706;">${'★'.repeat(r.estrellas)}</span>
                    </div>
                    <p style="color:var(--gray-700); margin-top:2px;">${r.texto}</p>
                </div>
            `).join('');

            document.getElementById('modalProdBody').innerHTML = `
                <div style="display: flex; gap: 18px; flex-wrap: wrap;">
                    <img src="${p.imagen_url}" style="width: 100%; max-width: 230px; height: 210px; object-fit: cover; border-radius: 8px;">
                    <div style="flex: 1; min-width: 250px;">
                        <span style="font-size: 0.78rem; font-weight: 700; color: var(--gray-500);">${p.marca} · SKU: ${p.id}</span>
                        <h2 style="font-size: 1.35rem; font-weight: 800; margin: 4px 0 8px;">${p.nombre}</h2>
                        <div style="font-size: 1.5rem; font-weight: 800; color: var(--jumbo-green); margin-bottom: 8px;">$${p.precio.toLocaleString('es-CL')} / ${p.unidad}</div>
                        <p style="font-size: 0.88rem; color: var(--gray-700); margin-bottom: 10px;">${p.descripcion || ''}</p>
                        <p style="font-size: 0.84rem;"><strong>Stock en bodega:</strong> ${p.stock} ${p.unidad}</p>
                        ${sustitutoHtml}
                        <button class="btn-checkout" onclick="agregarAlCarrito('${p.id}'); cerrarModal('modalProducto'); toggleCartDrawer();">+ Agregar al Carrito</button>
                    </div>
                </div>
                <div style="margin-top: 20px; padding-top: 14px; border-top: 2px solid var(--gray-200);">
                    <h4 style="font-weight: 800; margin-bottom: 8px;">⭐ Opiniones de Compradores (${revs.length})</h4>
                    ${revsHtml}
                    <form onsubmit="enviarResena(event, '${p.id}')" style="margin-top: 12px; display:flex; gap:8px;">
                        <input type="text" id="nuevaResenaTxt" class="form-input" style="flex:1;" placeholder="Escribe tu reseña verificada..." required>
                        <button type="submit" class="btn-coupon" style="background:var(--jumbo-green);">Publicar</button>
                    </form>
                </div>
            `;
            document.getElementById('modalProducto').style.display = 'flex';
        }

        function enviarResena(e, idProd) {
            e.preventDefault();
            const txt = document.getElementById('nuevaResenaTxt').value.trim();
            if (!txt) return;
            if (!resenasPorProducto[idProd]) resenasPorProducto[idProd] = [];
            resenasPorProducto[idProd].unshift({
                autor: usuarioActual ? usuarioActual.nombre : 'Cliente Invitado',
                estrellas: 5,
                texto: txt,
                fecha: new Date().toLocaleDateString('es-CL')
            });
            verFicha(idProd);
            filtrarCatalogo();
        }

        // =========================================================================
        // 3. GESTIÓN DEL CARRITO, CUPONES Y CÁLCULO DE DESPACHO (CON TOPE DE STOCK)
        // =========================================================================
        function agregarAlCarrito(idProducto, cantidad = 1) {
            const producto = catalogoProductos.find(p => p.id === idProducto);
            if (!producto) return;
            if (producto.stock <= 0) {
                mostrarToastStock(`⛔ ${producto.nombre} está agotado (0 ${producto.unidad} en bodega).`);
                return;
            }
            const actual = carrito[idProducto] ? carrito[idProducto].cantidad : 0;
            if (actual + cantidad > producto.stock + 1e-6) {
                mostrarToastStock(`⚠️ Stock máximo alcanzado: solo quedan ${producto.stock} ${producto.unidad} de ${producto.nombre}.`);
                return;
            }
            if (!carrito[idProducto]) carrito[idProducto] = { producto, cantidad: 0 };
            carrito[idProducto].producto = producto;
            carrito[idProducto].cantidad = +(actual + cantidad).toFixed(2);
            actualizarEstadoCarrito();
        }

        function modificarCantidad(idProducto, delta) {
            if (!carrito[idProducto]) return;
            const producto = catalogoProductos.find(p => p.id === idProducto) || carrito[idProducto].producto;
            const nuevaCant = +(carrito[idProducto].cantidad + delta).toFixed(2);
            if (delta > 0 && nuevaCant > producto.stock + 1e-6) {
                mostrarToastStock(`⚠️ Stock máximo alcanzado: solo quedan ${producto.stock} ${producto.unidad} de ${producto.nombre}.`);
                return;
            }
            carrito[idProducto].cantidad = nuevaCant;
            if (carrito[idProducto].cantidad <= 0) delete carrito[idProducto];
            actualizarEstadoCarrito();
        }

        function aplicarCupon() {
            const code = document.getElementById('couponInput').value.trim().toUpperCase();
            const msg = document.getElementById('couponStatusMsg');
            if (code === 'BIENVENIDA10') {
                cuponActivo = { codigo: 'BIENVENIDA10', tipo: 'pct', valor: 0.10, desc: 'Cupón BIENVENIDA10 (-10%)' };
                msg.innerHTML = '<span style="color:var(--jumbo-green); font-weight:700;">✔ Cupón BIENVENIDA10 aplicado (10% adicional).</span>';
            } else if (code === 'UTEM2026') {
                cuponActivo = { codigo: 'UTEM2026', tipo: 'fijo', valor: 5000, desc: 'Cupón UTEM2026 (-$5.000)' };
                msg.innerHTML = '<span style="color:var(--jumbo-green); font-weight:700;">✔ Cupón UTEM2026 aplicado ($5.000 de descuento).</span>';
            } else if (code === 'ENVIOGRATIS') {
                cuponActivo = { codigo: 'ENVIOGRATIS', tipo: 'envio', valor: 0, desc: 'Cupón ENVIOGRATIS' };
                msg.innerHTML = '<span style="color:var(--jumbo-green); font-weight:700;">✔ Despacho gratuito activado.</span>';
            } else {
                cuponActivo = null;
                msg.innerHTML = '<span style="color:#c92a2a;">✖ Cupón inválido. Prueba: BIENVENIDA10, UTEM2026 o ENVIOGRATIS.</span>';
            }
            actualizarEstadoCarrito();
        }

        function calcularTotalesCarrito() {
            let totalItems = 0, subtotalNeto = 0, subtotalAfectoCombo = 0;
            let tieneCarnico = false, tieneCarbon = false, tieneSal = false;

            for (const id in carrito) {
                const it = carrito[id];
                totalItems += it.cantidad;
                const sub = Math.round(it.cantidad * it.producto.precio);
                subtotalNeto += sub;
                if (it.producto.categoria === 'carnico') { tieneCarnico = true; subtotalAfectoCombo += sub; }
                if (it.producto.categoria === 'carbon') { tieneCarbon = true; subtotalAfectoCombo += sub; }
                if (it.producto.categoria === 'sal') { tieneSal = true; subtotalAfectoCombo += sub; }
            }

            const descuentoCombo = (tieneCarnico && tieneCarbon && tieneSal) ? Math.round(subtotalAfectoCombo * 0.10) : 0;
            let descuentoCupon = 0;
            if (cuponActivo) {
                if (cuponActivo.tipo === 'pct') descuentoCupon = Math.round((subtotalNeto - descuentoCombo) * cuponActivo.valor);
                else if (cuponActivo.tipo === 'fijo') descuentoCupon = Math.min(cuponActivo.valor, subtotalNeto - descuentoCombo);
            }

            const envio = (subtotalNeto === 0 || subtotalNeto >= 50000 || (cuponActivo && cuponActivo.tipo === 'envio')) ? 0 : 3990;
            const totalFinal = Math.max(0, subtotalNeto - descuentoCombo - descuentoCupon + envio);
            return { totalItems, subtotalNeto, descuentoCombo, descuentoCupon, envio, totalFinal };
        }

        function actualizarEstadoCarrito() {
            const t = calcularTotalesCarrito();
            document.getElementById('cartCountBadge').innerText = t.totalItems;
            document.getElementById('cartTotalHeader').innerText = `$${t.totalFinal.toLocaleString('es-CL')}`;

            const cont = document.getElementById('cartDrawerItems');
            const ids = Object.keys(carrito);
            if (ids.length === 0) {
                cont.innerHTML = '<p style="text-align: center; color: var(--gray-500); padding: 40px 0;">Tu carrito está vacío.</p>';
            } else {
                cont.innerHTML = ids.map(id => {
                    const it = carrito[id];
                    const sub = Math.round(it.cantidad * it.producto.precio);
                    return `
                        <div class="cart-item-row">
                            <img src="${it.producto.imagen_url}" class="cart-item-img" onerror="this.style.display='none'">
                            <div class="cart-item-info">
                                <div class="cart-item-name">${it.producto.nombre}</div>
                                <div class="cart-item-price">$${it.producto.precio.toLocaleString('es-CL')} x ${it.producto.unidad}</div>
                                <div class="cart-item-sub">$${sub.toLocaleString('es-CL')} CLP</div>
                            </div>
                            <div class="qty-stepper" style="max-width: 96px;">
                                <button class="btn-step" onclick="modificarCantidad('${id}', -1)">-</button>
                                <span class="step-val">${it.cantidad}</span>
                                <button class="btn-step" onclick="modificarCantidad('${id}', 1)">+</button>
                            </div>
                        </div>
                    `;
                }).join('');
            }

            document.getElementById('drawerSubtotal').innerText = `$${t.subtotalNeto.toLocaleString('es-CL')} CLP`;
            document.getElementById('rowComboDiscount').style.display = t.descuentoCombo > 0 ? 'flex' : 'none';
            document.getElementById('drawerDiscount').innerText = `-$${t.descuentoCombo.toLocaleString('es-CL')} CLP`;
            document.getElementById('rowCouponDiscount').style.display = t.descuentoCupon > 0 ? 'flex' : 'none';
            if (cuponActivo) document.getElementById('couponLabel').innerText = cuponActivo.desc + ':';
            document.getElementById('drawerCouponDiscount').innerText = `-$${t.descuentoCupon.toLocaleString('es-CL')} CLP`;
            document.getElementById('drawerShipping').innerText = t.envio === 0 ? 'GRATIS' : `$${t.envio.toLocaleString('es-CL')} CLP`;
            document.getElementById('drawerTotal').innerText = `$${t.totalFinal.toLocaleString('es-CL')} CLP`;
            filtrarCatalogo();
        }

        function toggleCartDrawer() {
            const d = document.getElementById('cartDrawer'), o = document.getElementById('drawerOverlay');
            if (d.classList.contains('open')) { d.classList.remove('open'); o.style.display = 'none'; }
            else { d.classList.add('open'); o.style.display = 'block'; }
        }

        // =========================================================================
        // 4. ASISTENTE IA (CONEXIÓN REAL A LOS 3 PARADIGMAS PYTHON)
        // =========================================================================
        function abrirModalIA() { document.getElementById('modalIA').style.display = 'flex'; }

        async function procesarAsadoIA(e) {
            e.preventDefault();
            const payload = {
                adultos: parseInt(document.getElementById('iaAdultos').value),
                ninos: parseInt(document.getElementById('iaNinos').value),
                vegetarianos: parseInt(document.getElementById('iaVegetarianos').value),
                presupuesto_maximo: parseFloat(document.getElementById('iaPresupuesto').value),
                tipo_corte_preferido: document.getElementById('iaCorte').value,
                paradigma: document.getElementById('iaParadigma').value
            };
            const res = await fetch('/api/carrito-evento', {
                method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
            });
            const boleta = await res.json();
            resultadoIAActual = boleta;

            const box = document.getElementById('resultadoIABox');
            box.style.display = 'block';
            box.innerHTML = `
                <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:8px; padding:14px;">
                    <div style="font-weight:800; margin-bottom:8px;">Diagnóstico (${payload.paradigma.toUpperCase()}): Total $${Math.round(boleta.total).toLocaleString('es-CL')} CLP</div>
                    ${boleta.descuento > 0 ? `<div class="alert-box success">🎉 Combo Parrillero (-10%): -$${Math.round(boleta.descuento).toLocaleString('es-CL')} CLP</div>` : ''}
                    ${boleta.ajustes_presupuesto && boleta.ajustes_presupuesto.length > 0 ? `<div class="alert-box">⚖️ Ajustes: ${boleta.ajustes_presupuesto.join(' · ')}</div>` : ''}
                    <button class="btn-checkout" onclick="cargarItemsIAlCarrito()">🛒 Transferir Propuesta al Carrito</button>
                </div>
            `;
        }

        function cargarItemsIAlCarrito() {
            if (!resultadoIAActual) return;
            carrito = {};
            resultadoIAActual.items.forEach(it => {
                const prod = catalogoProductos.find(p => p.id === it.id);
                if (prod) carrito[it.id] = { producto: prod, cantidad: it.cantidad };
            });
            actualizarEstadoCarrito();
            cerrarModal('modalIA');
            toggleCartDrawer();
        }

        // =========================================================================
        // 5. CUENTAS DE USUARIO, WISHLIST Y POSTVENTA (RMA)
        // =========================================================================
        function abrirModalCuenta() {
            renderizarModalCuenta('perfil');
            document.getElementById('modalCuenta').style.display = 'flex';
        }

        function renderizarModalCuenta(tab) {
            const body = document.getElementById('modalCuentaBody');
            if (!usuarioActual) {
                body.innerHTML = `
                    <div class="alert-box success">🎁 <strong>Beneficio de Registro:</strong> Crea tu cuenta hoy o inicia sesión con Google y recibe automáticamente el cupón <strong>BIENVENIDA10</strong> (10% de descuento) + acumulación de Puntos Parrilleros.</div>
                    <form onsubmit="iniciarSesionManual(event)">
                        <div class="form-group"><label>Nombre Completo:</label><input type="text" id="regNombre" class="form-input" placeholder="Ej: Matías González" required></div>
                        <div class="form-group"><label>Correo Electrónico:</label><input type="email" id="regEmail" class="form-input" placeholder="correo@utem.cl" required></div>
                        <button type="submit" class="btn-checkout">Crear Cuenta / Ingresar y Ganar 10%</button>
                    </form>
                    <button class="btn-checkout" style="background:#4285F4; margin-top:8px;" onclick="loginGoogleSimulado()">G · Continuar con Google (1-Click)</button>
                    <p style="text-align:center; font-size:0.8rem; color:var(--gray-500); margin-top:12px;">También puedes continuar comprando sin cuenta mediante <strong>Guest Checkout (Invitado)</strong>.</p>
                `;
                return;
            }

            const pedidosHtml = pedidosTienda.map(ped => `
                <div style="border:1px solid #e2e8f0; border-radius:8px; padding:12px; margin-bottom:10px; font-size:0.85rem;">
                    <div style="display:flex; justify-content:space-between; font-weight:700;">
                        <span>Orden #${ped.id} (${ped.fecha})</span>
                        <span style="color:var(--jumbo-green);">${ped.estado}</span>
                    </div>
                    <div>Tracking Logístico: <strong>${ped.tracking}</strong> · Total: <strong>$${ped.total.toLocaleString('es-CL')} CLP</strong></div>
                    <div style="margin-top:6px; display:flex; justify-content:space-between; align-items:center;">
                        <span style="color:var(--gray-500);">Postventa RMA: <strong>${ped.rmaEstado}</strong></span>
                        ${ped.rmaEstado === 'Sin solicitudes' ? `<button class="btn-detail" onclick="solicitarRMA('${ped.id}')">↩ Solicitar Devolución / RMA</button>` : ''}
                    </div>
                </div>
            `).join('');

            const wishHtml = Array.from(wishlist).map(id => {
                const p = catalogoProductos.find(x => x.id === id);
                return p ? `<div style="display:flex; justify-content:space-between; padding:6px 0; border-bottom:1px solid #eee;"><span>${p.nombre} ($${p.precio.toLocaleString('es-CL')})</span><button class="btn-detail" onclick="agregarAlCarrito('${p.id}')">+ Carrito</button></div>` : '';
            }).join('');

            body.innerHTML = `
                <div style="display:flex; justify-content:space-between; align-items:center; background:#ecfdf5; padding:12px; border-radius:8px; margin-bottom:14px;">
                    <div>
                        <strong style="font-size:1.05rem;">Hola, ${usuarioActual.nombre}</strong>
                        <div style="font-size:0.82rem; color:#065f46;">Puntos Parrilleros: <strong>${usuarioActual.puntos} pts</strong> · Cupón activo: <strong>BIENVENIDA10</strong></div>
                    </div>
                    <button class="btn-detail" onclick="cerrarSesion()">Cerrar Sesión</button>
                </div>
                <h4 style="font-weight:800; margin-bottom:8px;">📦 Mis Pedidos, Seguimiento y Postventa (RMA)</h4>
                ${pedidosHtml}
                <h4 style="font-weight:800; margin:14px 0 6px;">❤️ Mi Lista de Deseos (Wishlist)</h4>
                ${wishHtml || '<p style="font-size:0.85rem; color:var(--gray-500);">Sin productos guardados.</p>'}
            `;
        }

        function iniciarSesionManual(e) {
            e.preventDefault();
            const nombre = document.getElementById('regNombre').value.trim();
            usuarioActual = { nombre, email: document.getElementById('regEmail').value, puntos: 150 };
            activarBeneficioBienvenida();
        }

        function loginGoogleSimulado() {
            usuarioActual = { nombre: 'Estudiante UTEM (Google)', email: 'estudiante@utem.cl', puntos: 250 };
            activarBeneficioBienvenida();
        }

        function activarBeneficioBienvenida() {
            document.getElementById('btnAccount').innerHTML = `<span>👤 ${usuarioActual.nombre.split(' ')[0]} (${usuarioActual.puntos} pts)</span>`;
            document.getElementById('couponInput').value = 'BIENVENIDA10';
            aplicarCupon();
            renderizarModalCuenta('perfil');
        }

        function cerrarSesion() {
            usuarioActual = null;
            document.getElementById('btnAccount').innerHTML = '<span>👤 Ingresar / Mi Cuenta</span>';
            renderizarModalCuenta('perfil');
        }

        function solicitarRMA(idOrden) {
            const p = pedidosTienda.find(x => x.id === idOrden);
            if (p) {
                p.rmaEstado = 'En Revisión (Reembolso en proceso)';
                renderizarModalCuenta('perfil');
            }
        }

        // =========================================================================
        // 6. CHECKOUT MULTIMÉTODO SANDBOX (TARJETA / TRANSFERENCIA / BILLETERA)
        // =========================================================================
        function abrirModalCheckout() {
            const t = calcularTotalesCarrito();
            if (t.totalItems === 0) return;
            toggleCartDrawer();

            const body = document.getElementById('modalCheckoutBody');
            body.innerHTML = `
                <div class="alert-box success">
                    🔒 Conexión cifrada <strong>SSL/TLS 1.3</strong> · Pasarela de Pago Certificada <strong>PCI-DSS (Modo Prueba Académico)</strong>.
                </div>
                <form onsubmit="confirmarPagoSandbox(event)">
                    <div class="form-group">
                        <label>Tipo de Comprador:</label>
                        <input type="text" id="chkCliente" class="form-input" value="${usuarioActual ? usuarioActual.nombre + ' (Cuenta Registrada)' : 'Comprador Invitado (Guest Checkout)'}" required>
                    </div>
                    <div class="form-group">
                        <label>Dirección de Despacho / Retiro:</label>
                        <input type="text" id="chkDireccion" class="form-input" value="Av. José Pedro Alessandri 1242, Ñuñoa (Campus Macul UTEM)" required>
                    </div>
                    <div class="form-group">
                        <label>Seleccione Medio de Pago (Modo Sandbox):</label>
                        <select id="chkMetodo" class="form-select" onchange="toggleCuotasBox()">
                            <option value="Tarjeta Crédito/Débito (4524 •••• 9999)">💳 Tarjeta Crédito / Débito (Webpay Sandbox)</option>
                            <option value="Transferencia Bancaria (Khipu Sandbox)">🏦 Transferencia Bancaria Electrónica</option>
                            <option value="Billetera Digital (Google Pay / Apple Pay)">📱 Billetera Digital (Google Pay / Apple Pay / PayPal)</option>
                        </select>
                    </div>
                    <div class="form-group" id="boxCuotas">
                        <label>Cuotas (Pago a plazos):</label>
                        <select id="chkCuotas" class="form-select">
                            <option value="1 cuota sin interés">1 cuota sin interés ($${t.totalFinal.toLocaleString('es-CL')})</option>
                            <option value="3 cuotas precio contado">3 cuotas sin interés ($${Math.round(t.totalFinal/3).toLocaleString('es-CL')} c/u)</option>
                            <option value="6 cuotas precio contado">6 cuotas sin interés ($${Math.round(t.totalFinal/6).toLocaleString('es-CL')} c/u)</option>
                        </select>
                    </div>
                    <div style="background:#f8fafc; padding:12px; border-radius:8px; margin:12px 0; font-size:0.9rem;">
                        <div>Subtotal Neto: $${t.subtotalNeto.toLocaleString('es-CL')} CLP (IVA 19% incluido)</div>
                        ${t.descuentoCombo > 0 ? `<div style="color:var(--jumbo-green);">Combo Parrillero: -$${t.descuentoCombo.toLocaleString('es-CL')} CLP</div>` : ''}
                        ${t.descuentoCupon > 0 ? `<div style="color:var(--jumbo-green);">Cupón: -$${t.descuentoCupon.toLocaleString('es-CL')} CLP</div>` : ''}
                        <div>Despacho: ${t.envio === 0 ? 'GRATIS' : '$' + t.envio.toLocaleString('es-CL') + ' CLP'}</div>
                        <div style="font-size:1.2rem; font-weight:800; margin-top:6px;">Total a Pagar: $${t.totalFinal.toLocaleString('es-CL')} CLP</div>
                    </div>
                    <button type="submit" class="btn-checkout">✔ Confirmar y Simular Pago Aprobado</button>
                </form>
            `;
            document.getElementById('modalCheckout').style.display = 'flex';
        }

        function toggleCuotasBox() {
            const m = document.getElementById('chkMetodo').value;
            document.getElementById('boxCuotas').style.display = m.includes('Tarjeta') ? 'flex' : 'none';
        }

        async function confirmarPagoSandbox(e) {
            e.preventDefault();
            const btn = e.target.querySelector('button[type="submit"]');
            if (btn) { btn.disabled = true; btn.innerText = 'Procesando en Base de Datos SQLite...'; }

            const t = calcularTotalesCarrito();
            const cliente = document.getElementById('chkCliente').value;
            const metodo = document.getElementById('chkMetodo').value;

            const itemsCompra = Object.keys(carrito).map(id => {
                const p = carrito[id].producto;
                return { id: p.id, nombre: p.nombre, cantidad: carrito[id].cantidad, precio: p.precio };
            });

            try {
                const res = await fetch('/api/checkout', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        cliente,
                        metodo_pago: metodo,
                        total: t.totalFinal,
                        items: itemsCompra
                    })
                });
                const data = await res.json();
                if (!res.ok || data.status !== 'ok') {
                    mostrarToastStock('✖ ' + (data.error || 'Error de stock en base de datos'));
                    if (btn) { btn.disabled = false; btn.innerText = '✔ Confirmar y Simular Pago Aprobado'; }
                    return;
                }

                // Sincronizar catálogo y pedidos con lo persistido en SQLite
                catalogoProductos = data.productos;
                pedidosTienda.unshift(data.orden);
                if (usuarioActual) usuarioActual.puntos += Math.floor(t.totalFinal / 1000);

                const orden = data.orden;
                document.getElementById('modalCheckoutBody').innerHTML = `
                    <div style="text-align:center; margin-bottom:16px;">
                        <span style="background:#ecfdf5; color:var(--jumbo-green); border:2px solid var(--jumbo-green); padding:5px 14px; border-radius:20px; font-weight:800;">✔ PAGO APROBADO Y STOCK DESCONTADO EN BD</span>
                        <h2 style="margin-top:10px; font-weight:800;">Orden #${orden.id}</h2>
                        <p style="font-size:0.84rem; color:var(--gray-500);">${orden.fecha} · Código Rastreo: <strong>${orden.tracking}</strong></p>
                    </div>
                    <div style="background:#f8fafc; padding:12px; border-radius:8px; font-size:0.86rem; margin-bottom:14px;">
                        <strong>Cliente:</strong> ${orden.cliente}<br>
                        <strong>Medio de Pago:</strong> ${orden.metodoPago}<br>
                        <strong>Base de Datos:</strong> Stock descontado permanentemente en <code>data/tienda.db</code> (SQLite) y <code>catalogo_tienda.json</code>.
                    </div>
                    <div style="font-size:1.25rem; font-weight:800; text-align:right; margin-bottom:14px;">TOTAL PAGADO: $${t.totalFinal.toLocaleString('es-CL')} CLP</div>
                    <button class="btn-checkout" onclick="finalizarOrdenYLimpiar()">Cerrar y Volver a la Tienda</button>
                `;
            } catch (err) {
                mostrarToastStock('✖ Error de conexión con el servidor: ' + err.message);
                if (btn) { btn.disabled = false; btn.innerText = '✔ Confirmar y Simular Pago Aprobado'; }
            }
        }

        function finalizarOrdenYLimpiar() {
            carrito = {};
            cuponActivo = null;
            actualizarEstadoCarrito();
            cerrarModal('modalCheckout');
        }

        // =========================================================================
        // 7. PANEL ADMINISTRATIVO BACKEND (INVENTARIO / PEDIDOS / ANALÍTICA / ERP)
        // =========================================================================
        function abrirModalAdmin() {
            renderizarAdmin('inventario');
            document.getElementById('modalAdmin').style.display = 'flex';
        }

        function renderizarAdmin(tab) {
            const body = document.getElementById('modalAdminBody');
            const rolesSelect = `
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; background:#f8fafc; padding:10px 14px; border-radius:8px;">
                    <span style="font-size:0.86rem;"><strong>Control de Acceso por Rol:</strong></span>
                    <select class="sort-select" onchange="rolAdminActual=this.value; renderizarAdmin('${tab}')">
                        <option ${rolAdminActual==='Administrador'?'selected':''}>Administrador</option>
                        <option ${rolAdminActual==='Bodega'?'selected':''}>Bodega</option>
                        <option ${rolAdminActual==='Atención al Cliente'?'selected':''}>Atención al Cliente</option>
                    </select>
                </div>
            `;

            const tabsNav = `
                <div class="tabs-nav">
                    <button class="tab-btn ${tab==='inventario'?'active':''}" onclick="renderizarAdmin('inventario')">📦 Inventario y Productos</button>
                    <button class="tab-btn ${tab==='pedidos'?'active':''}" onclick="renderizarAdmin('pedidos')">🚚 Pedidos, Tracking y RMA</button>
                    <button class="tab-btn ${tab==='analitica'?'active':''}" onclick="renderizarAdmin('analitica')">📊 Analítica y GA4</button>
                    <button class="tab-btn ${tab==='integraciones'?'active':''}" onclick="renderizarAdmin('integraciones')">🔗 ERP, CRM, Email & GDPR</button>
                </div>
            `;

            let content = '';
            if (tab === 'inventario') {
                const rows = catalogoProductos.map((p, idx) => `
                    <tr>
                        <td><code>${p.id}</code></td>
                        <td><strong>${p.nombre}</strong></td>
                        <td>${p.categoria}</td>
                        <td>$${p.precio.toLocaleString('es-CL')}</td>
                        <td>
                            <input type="number" id="stock-input-${p.id}" min="0" step="0.5" value="${p.stock}" style="width:74px; padding:5px; border:1px solid #cbd5e1; border-radius:6px; font-weight:600;" oninput="actualizarVistaStockLocal(${idx}, this.value)"> ${p.unidad}
                        </td>
                        <td id="alerta-stock-${p.id}">${p.stock <= 3 ? '<span style="color:#c92a2a; font-weight:700;">⚠️ Crítico</span>' : '<span style="color:var(--jumbo-green); font-weight:600;">Normal</span>'}</td>
                        <td>
                            <button onclick="guardarStockIndividual('${p.id}', this)" style="background:#00843D; color:#ffffff; border:none; padding:6px 12px; border-radius:6px; font-size:0.8rem; font-weight:700; cursor:pointer;">💾 Guardar</button>
                        </td>
                    </tr>
                `).join('');
                content = `
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px; background:#ecfdf5; border:1px solid #a7f3d0; padding:12px 14px; border-radius:8px;">
                        <div style="font-size:0.84rem; color:#065f46;">
                            <strong>Base de Datos Local SQLite (<code>data/tienda.db</code>) + JSON Activa:</strong> Stock y compras se guardan permanentemente en disco.
                        </div>
                        <button id="btnGuardarTodoStock" onclick="guardarTodoElStock()" style="background:#00843D; color:#ffffff; border:none; padding:10px 18px; border-radius:8px; font-size:0.88rem; font-weight:800; cursor:pointer; box-shadow:0 3px 10px rgba(0,132,61,0.3);">
                            💾 Guardar Todos los Cambios
                        </button>
                    </div>
                    <div id="adminSaveStatus" style="display:none; margin-bottom:10px;"></div>
                    <table class="data-table">
                        <thead><tr><th>SKU</th><th>Producto</th><th>Categoría</th><th>Precio</th><th>Stock Real</th><th>Alerta</th><th>Acción</th></tr></thead>
                        <tbody>${rows}</tbody>
                    </table>
                `;
            } else if (tab === 'pedidos') {
                const rows = pedidosTienda.map((ped, idx) => `
                    <tr>
                        <td><strong>#${ped.id}</strong><br><small>${ped.fecha}</small></td>
                        <td>${ped.cliente}</td>
                        <td>$${ped.total.toLocaleString('es-CL')}</td>
                        <td><code>${ped.tracking}</code></td>
                        <td>
                            <select class="sort-select" onchange="pedidosTienda[${idx}].estado=this.value">
                                ${['Recibido', 'En Preparación', 'Enviado', 'Entregado', 'Cancelado'].map(st => `<option ${ped.estado===st?'selected':''}>${st}</option>`).join('')}
                            </select>
                        </td>
                        <td>${ped.rmaEstado}</td>
                    </tr>
                `).join('');
                content = `
                    <table class="data-table">
                        <thead><tr><th>Orden</th><th>Cliente</th><th>Total</th><th>Etiqueta Envío</th><th>Estado Logístico</th><th>Postventa RMA</th></tr></thead>
                        <tbody>${rows}</tbody>
                    </table>
                `;
            } else if (tab === 'analitica') {
                const ventasTot = pedidosTienda.reduce((acc, p) => acc + p.total, 0);
                const ticketProm = pedidosTienda.length ? Math.round(ventasTot / pedidosTienda.length) : 0;
                content = `
                    <div class="kpi-grid">
                        <div class="kpi-card"><div class="kpi-val">$${ventasTot.toLocaleString('es-CL')}</div><div class="kpi-lbl">Volumen Total Ventas</div></div>
                        <div class="kpi-card"><div class="kpi-val">$${ticketProm.toLocaleString('es-CL')}</div><div class="kpi-lbl">Ticket Promedio</div></div>
                        <div class="kpi-card"><div class="kpi-val">4.8%</div><div class="kpi-lbl">Tasa de Conversión</div></div>
                        <div class="kpi-card"><div class="kpi-val">21.4%</div><div class="kpi-lbl">Tasa Abandono Carrito</div></div>
                    </div>
                    <div class="alert-box success">📈 <strong>Google Analytics 4 (GA4):</strong> Eventos <code>add_to_cart</code>, <code>begin_checkout</code> y <code>purchase</code> instrumentados en el flujo del usuario.</div>
                `;
            } else if (tab === 'integraciones') {
                content = `
                    <div class="kpi-grid">
                        <div class="kpi-card"><strong>🏢 ERP Centralizado</strong><p style="font-size:0.8rem; margin-top:4px;">Sincronización de facturación electrónica (SII), contabilidad y stock maestro en <code>catalogo_tienda.json</code>.</p></div>
                        <div class="kpi-card"><strong>🤝 CRM Clientes</strong><p style="font-size:0.8rem; margin-top:4px;">Historial unificado de órdenes, puntos de fidelidad y tickets de devolución RMA.</p></div>
                        <div class="kpi-card"><strong>✉️ Email Marketing</strong><p style="font-size:0.8rem; margin-top:4px;">Automatización de correos de recuperación de carrito abandonado y cupón <code>BIENVENIDA10</code>.</p></div>
                        <div class="kpi-card"><strong>🌐 SEO & Privacidad</strong><p style="font-size:0.8rem; margin-top:4px;">Meta etiquetas OpenGraph, <a href="/sitemap.xml" target="_blank">/sitemap.xml</a> y cumplimiento Ley 19.628 / GDPR.</p></div>
                    </div>
                `;
            }

            body.innerHTML = rolesSelect + tabsNav + content;
        }

        function actualizarVistaStockLocal(idx, valor) {
            const num = parseFloat(valor);
            if (isNaN(num) || num < 0) return;
            catalogoProductos[idx].stock = num;
            const id = catalogoProductos[idx].id;
            const celda = document.getElementById('alerta-stock-' + id);
            if (celda) {
                celda.innerHTML = num <= 3
                    ? '<span style="color:#c92a2a; font-weight:700;">⚠️ Crítico</span>'
                    : '<span style="color:var(--jumbo-green); font-weight:600;">Normal</span>';
            }
            filtrarCatalogo();
        }

        async function guardarStockIndividual(idProd, btnEl) {
            const inp = document.getElementById('stock-input-' + idProd);
            const nuevoStock = parseFloat(inp.value);
            if (isNaN(nuevoStock) || nuevoStock < 0) return;

            const textoOriginal = btnEl.innerHTML;
            btnEl.disabled = true;
            btnEl.innerHTML = 'Guardando...';
            try {
                const res = await fetch('/api/products/stock', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ cambios: [{ id: idProd, stock: nuevoStock }] })
                });
                const data = await res.json();
                if (res.ok && data.status === 'ok') {
                    catalogoProductos = data.productos;
                    filtrarCatalogo();
                    mostrarEstadoGuardado(`✔ Stock de <strong>${idProd}</strong> guardado permanentemente en la base de datos (${nuevoStock}).`);
                    btnEl.innerHTML = '✔ Guardado';
                    setTimeout(() => { btnEl.innerHTML = textoOriginal; btnEl.disabled = false; }, 1400);
                } else {
                    throw new Error(data.error || 'Error al guardar');
                }
            } catch (err) {
                mostrarEstadoGuardado('✖ Error al guardar en el servidor: ' + err.message, true);
                btnEl.innerHTML = textoOriginal;
                btnEl.disabled = false;
            }
        }

        async function guardarTodoElStock() {
            const btn = document.getElementById('btnGuardarTodoStock');
            btn.disabled = true;
            btn.innerHTML = 'Guardando cambios...';
            const cambios = catalogoProductos.map(p => {
                const inp = document.getElementById('stock-input-' + p.id);
                const val = inp ? parseFloat(inp.value) : p.stock;
                return { id: p.id, stock: isNaN(val) || val < 0 ? p.stock : val };
            });
            try {
                const res = await fetch('/api/products/stock', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ cambios })
                });
                const data = await res.json();
                if (res.ok && data.status === 'ok') {
                    catalogoProductos = data.productos;
                    filtrarCatalogo();
                    mostrarEstadoGuardado(`✔ Se guardaron permanentemente los <strong>${data.actualizados} productos</strong> en <code>catalogo_tienda.json</code>. Puedes recargar la página (F5) y los cambios se mantendrán.`);
                } else {
                    throw new Error(data.error || 'Error al guardar');
                }
            } catch (err) {
                mostrarEstadoGuardado('✖ Error al guardar el inventario: ' + err.message, true);
            } finally {
                btn.disabled = false;
                btn.innerHTML = '💾 Guardar Todos los Cambios';
            }
        }

        function mostrarEstadoGuardado(htmlMsg, esError = false) {
            const box = document.getElementById('adminSaveStatus');
            if (!box) return;
            box.style.display = 'block';
            box.className = esError ? 'alert-box' : 'alert-box success';
            box.innerHTML = htmlMsg;
        }

        function cerrarModal(id) { document.getElementById(id).style.display = 'none'; }

        cargarProductos();
    </script>
</body>
</html>
"""


class ManejadorTienda(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urllib.parse.urlparse(self.path)

        if url.path in ["/", "/index.html"]:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TIENDA.encode("utf-8"))

        elif url.path == "/api/products":
            datos = cargar_catalogo()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(datos, ensure_ascii=False).encode("utf-8"))

        elif url.path == "/api/export/shopify.csv":
            if os.path.exists(RUTA_SHOPIFY_CSV):
                with open(RUTA_SHOPIFY_CSV, "rb") as f_csv:
                    contenido_csv = f_csv.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/csv; charset=utf-8")
                self.send_header("Content-Disposition", 'attachment; filename="catalogo_shopify_utem.csv"')
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(contenido_csv)
            else:
                self.send_response(404)
                self.end_headers()

        elif url.path == "/sitemap.xml":
            sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>http://localhost:8000/</loc><priority>1.0</priority></url>
  <url><loc>http://localhost:8000/api/products</loc><priority>0.8</priority></url>
  <url><loc>http://localhost:8000/api/export/shopify.csv</loc><priority>0.6</priority></url>
</urlset>"""
            self.send_response(200)
            self.send_header("Content-Type", "application/xml; charset=utf-8")
            self.end_headers()
            self.wfile.write(sitemap.encode("utf-8"))

        elif url.path == "/api/orders":
            pedidos = obtener_pedidos_db()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps({"pedidos": pedidos}, ensure_ascii=False).encode("utf-8"))

        elif url.path == "/api/health":
            resp = {"status": "ok", "app": "Parrilleros UTEM Retail", "engine": "Python 3.12 + SQLite3"}
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(resp).encode("utf-8"))

        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)

        if url.path == "/api/carrito-evento":
            longitud = int(self.headers.get("Content-Length", 0))
            cuerpo = self.rfile.read(longitud).decode("utf-8")

            try:
                datos_req = json.loads(cuerpo)
            except Exception:
                self.send_response(400)
                self.end_headers()
                return

            adultos = int(datos_req.get("adultos", 10))
            ninos = int(datos_req.get("ninos", 4))
            vegetarianos = int(datos_req.get("vegetarianos", 2))
            presupuesto = float(datos_req.get("presupuesto_maximo", 120000.0))
            corte = datos_req.get("tipo_corte_preferido", "prod_01")
            paradigma = datos_req.get("paradigma", "poo").lower()

            evento_input = {
                "nombre_evento": f"Asado Asistido por IA ({adultos + ninos + vegetarianos} comensales)",
                "comensales": {"adultos": adultos, "ninos": ninos, "vegetarianos": vegetarianos},
                "preferencias": {"incluir_alcohol": False, "tipo_corte_preferido": corte},
                "presupuesto_maximo": presupuesto
            }

            if paradigma == "imperativo":
                boleta = procesar_carrito_imperativo(RUTA_CATALOGO, evento_input)
            elif paradigma == "funcional":
                boleta = procesar_carrito_funcional(RUTA_CATALOGO, evento_input)
            else:
                boleta = procesar_carrito_poo(RUTA_CATALOGO, evento_input)

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(boleta, ensure_ascii=False).encode("utf-8"))

        elif url.path == "/api/products/stock":
            longitud = int(self.headers.get("Content-Length", 0))
            cuerpo = self.rfile.read(longitud).decode("utf-8")

            try:
                datos_req = json.loads(cuerpo)
                cambios = datos_req.get("cambios", [])
            except Exception:
                self.send_response(400)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "error": "Formato inválido"}).encode("utf-8"))
                return

            actualizados, productos_db = actualizar_stocks_db(cambios)

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            resp = {
                "status": "ok",
                "actualizados": actualizados,
                "productos": productos_db,
            }
            self.wfile.write(json.dumps(resp, ensure_ascii=False).encode("utf-8"))

        elif url.path == "/api/checkout":
            longitud = int(self.headers.get("Content-Length", 0))
            cuerpo = self.rfile.read(longitud).decode("utf-8")

            try:
                datos_req = json.loads(cuerpo)
                cliente = datos_req.get("cliente", "Invitado")
                metodo_pago = datos_req.get("metodo_pago", "Sandbox")
                total = float(datos_req.get("total", 0))
                items = datos_req.get("items", [])
            except Exception:
                self.send_response(400)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "error": "Datos de checkout inválidos"}).encode("utf-8"))
                return

            ok, resultado = procesar_compra_db(cliente, metodo_pago, total, items)
            codigo_http = 200 if ok else 409
            self.send_response(codigo_http)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(resultado, ensure_ascii=False).encode("utf-8"))

        elif url.path == "/api/orders/update":
            longitud = int(self.headers.get("Content-Length", 0))
            cuerpo = self.rfile.read(longitud).decode("utf-8")
            try:
                datos_req = json.loads(cuerpo)
                actualizar_pedido_db(
                    datos_req.get("id"),
                    estado=datos_req.get("estado"),
                    rma_estado=datos_req.get("rma_estado"),
                )
            except Exception:
                self.send_response(400)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode("utf-8"))

        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        pass


def iniciar_servidor(puerto=None, host="0.0.0.0"):
    if puerto is None:
        puerto = int(os.environ.get("PORT", 8000))
    servidor = HTTPServer((host, puerto), ManejadorTienda)
    print("\n" + "═" * 74)
    print(" 🚀 SERVIDOR SUPERMERCADO RETAIL COMPLETO (UTEM - LENGUAJES)")
    print(f" URL Local: http://localhost:{puerto}")
    print("═" * 74)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor web detenido.")


if __name__ == "__main__":
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", 8000))
    iniciar_servidor(puerto)
