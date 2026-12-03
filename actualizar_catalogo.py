import json
import os

REPO_DIR = '/home/frog/.gemini/antigravity/scratch/proyecto_lenguajes'

def wm(filename):
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{filename}?width=600"

productos_40 = [
    # --- 1 al 8: BASE OFICIAL (INTACTOS EN REGLAS, PRECIOS Y STOCK) ---
    {
        "id": "prod_01", "nombre": "Lomo Vetado Vacuno", "marca": "Carnes Selección UTEM",
        "categoria": "carnico", "precio": 14990, "unidad": "kg", "stock": 50.0, "sustituto_id": "prod_02",
        "descripcion": "Corte parrillero premium con infiltración de grasa que garantiza terneza y máxima jugosidad.",
        "imagen_url": wm("Rib-steak-raw-MCB.jpg")
    },
    {
        "id": "prod_02", "nombre": "Sobrecostilla Vacuno", "marca": "Tradición Ganadera",
        "categoria": "carnico", "precio": 9990, "unidad": "kg", "stock": 15.0, "sustituto_id": None,
        "descripcion": "Corte vacuno sabroso y versátil. Sustituto oficial ante quiebre de stock.",
        "imagen_url": wm("Steak_auf_Grill.jpg")
    },
    {
        "id": "prod_03", "nombre": "Chorizo Parrillero Artesanal", "marca": "Embutidos Don Juan",
        "categoria": "carnico", "precio": 4990, "unidad": "pack", "stock": 20.0, "sustituto_id": None,
        "descripcion": "Pack de 5 chorizos artesanales aliñados al estilo campestre chileno.",
        "imagen_url": wm("Chorizos_a_la_parrilla.jpg")
    },
    {
        "id": "prod_04", "nombre": "Hamburguesa de Lentejas / Garbanzos", "marca": "GreenParrilla Veggie",
        "categoria": "vegetariano", "precio": 3990, "unidad": "pack", "stock": 10.0, "sustituto_id": None,
        "descripcion": "Pack de 4 hamburguesas 100% vegetales ricas en proteína, ideales para parrilla.",
        "imagen_url": wm("Veggie-Burger.JPG")
    },
    {
        "id": "prod_05", "nombre": "Pimiento Morrón Rojo", "marca": "Huerto del Maipo",
        "categoria": "vegetariano", "precio": 1200, "unidad": "unidad", "stock": 30.0, "sustituto_id": None,
        "descripcion": "Pimiento fresco de pulpa gruesa y dulce, perfecto para asar relleno.",
        "imagen_url": wm("Red_bell_pepper.jpg")
    },
    {
        "id": "prod_06", "nombre": "Carbón Vegetal Espino 2.5kg", "marca": "Fuego Noble",
        "categoria": "carbon", "precio": 3500, "unidad": "bolsa", "stock": 12.0, "sustituto_id": None,
        "descripcion": "Bolsa de 2.5 kg de carbón vegetal de espino. Brasa parejo y duradera.",
        "imagen_url": wm("Charcoal_grill.jpg")
    },
    {
        "id": "prod_07", "nombre": "Sal Parrillera Gruesa 1kg", "marca": "Salinas de Cáhuil",
        "categoria": "sal", "precio": 1500, "unidad": "bolsa", "stock": 25.0, "sustituto_id": None,
        "descripcion": "Sal marina gruesa artesanal para realzar los jugos de la carne.",
        "imagen_url": wm("Saltmill.jpg")
    },
    {
        "id": "prod_08", "nombre": "Bebida Gaseosa 2.5L", "marca": "Embonor Clásica",
        "categoria": "bebida", "precio": 2500, "unidad": "botella", "stock": 18.0, "sustituto_id": None,
        "descripcion": "Botella familiar de 2.5 litros de refresco gaseoso clásico.",
        "imagen_url": wm("Coca_Cola_Flasche_-_Original_Taste.jpg")
    },

    # --- 9 al 24: EXPANSIÓN PARRILLERA ---
    {
        "id": "prod_09", "nombre": "Entraña Vacuno Nacional", "marca": "Carnes Ñuble",
        "categoria": "carnico", "precio": 18990, "unidad": "kg", "stock": 8.0, "sustituto_id": "prod_02",
        "descripcion": "Corte delgado de cocción rápida a fuego vivo y sabor intenso.",
        "imagen_url": wm("Skirt_Steak.jpg")
    },
    {
        "id": "prod_10", "nombre": "Punta Picana Vacuno", "marca": "Pampa Mía",
        "categoria": "carnico", "precio": 12990, "unidad": "kg", "stock": 10.0, "sustituto_id": "prod_02",
        "descripcion": "Corte triangular con cobertura de grasa que concentra jugos y sabor.",
        "imagen_url": wm("Sirloin_steak.JPG")
    },
    {
        "id": "prod_11", "nombre": "Longaniza Tradicional de Chillán", "marca": "Don Teo Artesanal",
        "categoria": "carnico", "precio": 5490, "unidad": "pack", "stock": 15.0, "sustituto_id": "prod_03",
        "descripcion": "Pack de 5 longanizas ahumadas con madera nativa y especias chilenas.",
        "imagen_url": wm("Hot_chorizo_links.jpg")
    },
    {
        "id": "prod_12", "nombre": "Filete Vacuno Grillé", "marca": "Carnes Selección UTEM",
        "categoria": "carnico", "precio": 21990, "unidad": "kg", "stock": 6.0, "sustituto_id": "prod_01",
        "descripcion": "El corte más blando y magro del vacuno, ideal para medallones a la brasa.",
        "imagen_url": wm("Filet_de_b%C5%93uf_grill%C3%A9.jpg")
    },
    {
        "id": "prod_13", "nombre": "Queso Provolone para Parrilla", "marca": "Santa Rosa",
        "categoria": "vegetariano", "precio": 3990, "unidad": "unidad", "stock": 20.0, "sustituto_id": None,
        "descripcion": "Rodaja de 200g de queso provolone para dorar directo a la parrilla.",
        "imagen_url": wm("Provolone_layered.jpg")
    },
    {
        "id": "prod_14", "nombre": "Champiñones Portobello Gigantes", "marca": "Fungi Del Valle",
        "categoria": "vegetariano", "precio": 2490, "unidad": "bandeja", "stock": 18.0, "sustituto_id": "prod_05",
        "descripcion": "Bandeja de 300g ideales para rellenar con queso y hierbas a la brasa.",
        "imagen_url": wm("Portobello_mushrooms.jpg")
    },
    {
        "id": "prod_15", "nombre": "Choclos Dulces Selección", "marca": "AgroFresco Central",
        "categoria": "vegetariano", "precio": 1990, "unidad": "malla", "stock": 25.0, "sustituto_id": None,
        "descripcion": "Malla de 3 choclos tiernos para asar con mantequilla y sal.",
        "imagen_url": wm("Sweet_corn.jpg")
    },
    {
        "id": "prod_16", "nombre": "Carbón Quebracho Blanco 4kg", "marca": "Fuego Sureño Premium",
        "categoria": "carbon", "precio": 5990, "unidad": "bolsa", "stock": 15.0, "sustituto_id": "prod_06",
        "descripcion": "Carbón denso de alto poder calórico y más de 3 horas de brasa.",
        "imagen_url": wm("Cook_on_bbq_charcoal.jpg")
    },
    {
        "id": "prod_17", "nombre": "Briketas y Encendido Rápido 3kg", "marca": "PyroEco Chile",
        "categoria": "carbon", "precio": 4290, "unidad": "caja", "stock": 30.0, "sustituto_id": "prod_06",
        "descripcion": "Briketas compactas para encendido limpio, uniforme y sin chispas.",
        "imagen_url": wm("Charcoal_Grill_-_Bottom_Vents_and_Indirect_Cooking.jpg")
    },
    {
        "id": "prod_18", "nombre": "Chimichurri Parrillero Artesanal 250ml", "marca": "El Quincho Gourmet",
        "categoria": "abarrote", "precio": 2990, "unidad": "frasco", "stock": 22.0, "sustituto_id": None,
        "descripcion": "Macerado en aceite de oliva con ajo, ají cacho de cabra y perejil.",
        "imagen_url": wm("Chimichurri2.jpg")
    },
    {
        "id": "prod_19", "nombre": "Jugo Natural Naranja 1.5L", "marca": "Guallarauco",
        "categoria": "bebida", "precio": 2990, "unidad": "botella", "stock": 20.0, "sustituto_id": "prod_08",
        "descripcion": "Jugo 100% fruta natural prensada sin azúcar añadida.",
        "imagen_url": wm("Orange_juice_1.jpg")
    },
    {
        "id": "prod_20", "nombre": "Agua Mineral con Gas 1.6L", "marca": "San Pellegrino / Vital",
        "categoria": "bebida", "precio": 1490, "unidad": "botella", "stock": 35.0, "sustituto_id": "prod_08",
        "descripcion": "Agua mineral natural gasificada de vertiente.",
        "imagen_url": wm("San_Pellegrino_mineral_water.jpg")
    },
    {
        "id": "prod_21", "nombre": "Costillar de Cerdo BBQ", "marca": "Agrosuper Selección",
        "categoria": "carnico", "precio": 8990, "unidad": "kg", "stock": 12.0, "sustituto_id": "prod_02",
        "descripcion": "Costillar de cerdo jugoso ideal para cocción lenta a la parrilla.",
        "imagen_url": wm("BBQ_RIBS_pork_side_ribs.jpg")
    },
    {
        "id": "prod_22", "nombre": "Pechuga de Pollo Deshuesada", "marca": "Ariztía",
        "categoria": "carnico", "precio": 5490, "unidad": "kg", "stock": 14.0, "sustituto_id": None,
        "descripcion": "Pechuga fresca sin hueso ideal para brochetas y menú liviano.",
        "imagen_url": wm("CHICKEN_BREAST.jpg")
    },
    {
        "id": "prod_23", "nombre": "Pebre Chileno Artesanal 300g", "marca": "El Quincho Gourmet",
        "categoria": "abarrote", "precio": 2290, "unidad": "frasco", "stock": 20.0, "sustituto_id": None,
        "descripcion": "Pebre fresco tradicional con tomate, cilantro, cebolla y ají verde.",
        "imagen_url": wm("Pebre.jpg")
    },
    {
        "id": "prod_24", "nombre": "Cerveza Sin Alcohol 0.0% 500ml", "marca": "Kunstmann Valdivia",
        "categoria": "bebida", "precio": 1990, "unidad": "botella", "stock": 24.0, "sustituto_id": "prod_08",
        "descripcion": "Botella de cerveza artesanal refrescante 0.0% grados de alcohol.",
        "imagen_url": wm("Beer_bottle.JPG")
    },

    # --- 25 al 40: NUEVOS PRODUCTOS REALES PARA COMPLETAR 40 SKUs ---
    {
        "id": "prod_25", "nombre": "Bife Ancho Ribeye Premium", "marca": "Angus Patagonia",
        "categoria": "carnico", "precio": 17990, "unidad": "kg", "stock": 9.0, "sustituto_id": "prod_01",
        "descripcion": "Corte argentino-chileno madurado con marmoleo superior.",
        "imagen_url": wm("Longhorn_Steakhouse_Ribeye_steak.jpg")
    },
    {
        "id": "prod_26", "nombre": "Chuletas de Cordero Magallánico", "marca": "Estancia Austral",
        "categoria": "carnico", "precio": 15990, "unidad": "kg", "stock": 7.0, "sustituto_id": "prod_02",
        "descripcion": "Chuletas tiernas de cordero criadas en praderas patagónicas.",
        "imagen_url": wm("Lamb_Chops.JPG")
    },
    {
        "id": "prod_27", "nombre": "Costillar de Cerdo Crudo Entero", "marca": "PorkChile",
        "categoria": "carnico", "precio": 7990, "unidad": "kg", "stock": 11.0, "sustituto_id": "prod_21",
        "descripcion": "Pieza entera fresca lista para marinar con limón, ajo y romero.",
        "imagen_url": wm("Pork_spare_ribs.jpg")
    },
    {
        "id": "prod_28", "nombre": "Tocino Ahumado Laminado 250g", "marca": "Cecinas Llanquihue",
        "categoria": "carnico", "precio": 3890, "unidad": "pack", "stock": 18.0, "sustituto_id": None,
        "descripcion": "Tocino ahumado en madera de ulmo para envolver brochetas o quesos.",
        "imagen_url": wm("Bacon_%281%29.jpg")
    },
    {
        "id": "prod_29", "nombre": "Hamburguesa Vacuno Clásica Pack 4u", "marca": "La Crianza",
        "categoria": "carnico", "precio": 5290, "unidad": "pack", "stock": 20.0, "sustituto_id": "prod_03",
        "descripcion": "Hamburguesas 100% carne vacuna de 150g cada una.",
        "imagen_url": wm("Hamburger_sandwich.jpg")
    },
    {
        "id": "prod_30", "nombre": "Marraqueta Fresca Pack 6 Unidades", "marca": "Panadería UTEM",
        "categoria": "abarrote", "precio": 1690, "unidad": "bolsa", "stock": 30.0, "sustituto_id": None,
        "descripcion": "Pan batido crocante recién horneado, indispensable para choripanes.",
        "imagen_url": wm("Marraqueta_bread.jpg")
    },
    {
        "id": "prod_31", "nombre": "Pan de Ajo y Mantequilla 300g", "marca": "Boulangerie Sur",
        "categoria": "abarrote", "precio": 2690, "unidad": "pack", "stock": 16.0, "sustituto_id": "prod_30",
        "descripcion": "Pan rústico precortado con mantequilla de ajo y perejil para tostar en parrilla.",
        "imagen_url": wm("Garlicbread.jpg")
    },
    {
        "id": "prod_32", "nombre": "Baguette Rústica Artesanal", "marca": "Panadería UTEM",
        "categoria": "abarrote", "precio": 1490, "unidad": "unidad", "stock": 22.0, "sustituto_id": "prod_30",
        "descripcion": "Barra francesa tradicional de corteza crujiente.",
        "imagen_url": wm("Baguette.jpg")
    },
    {
        "id": "prod_33", "nombre": "Palta Hass Seleccionada 1kg", "marca": "Valle de Quillota",
        "categoria": "vegetariano", "precio": 4990, "unidad": "malla", "stock": 15.0, "sustituto_id": None,
        "descripcion": "Paltas Hass cremosas maduradas al punto para guacamole o acompañamiento.",
        "imagen_url": wm("Avocado.jpg")
    },
    {
        "id": "prod_34", "nombre": "Tomates Limachinos 1kg", "marca": "Huerto del Maipo",
        "categoria": "vegetariano", "precio": 2190, "unidad": "malla", "stock": 24.0, "sustituto_id": None,
        "descripcion": "Tomates jugosos de piel fina para ensalada a la chilena.",
        "imagen_url": wm("Tomato_je.jpg")
    },
    {
        "id": "prod_35", "nombre": "Cebolla Morada Fresca 1kg", "marca": "AgroFresco Central",
        "categoria": "vegetariano", "precio": 1590, "unidad": "malla", "stock": 28.0, "sustituto_id": None,
        "descripcion": "Cebolla morada dulce ideal para ensaladas, pebre o asar en rodajas.",
        "imagen_url": wm("Red_onion.jpg")
    },
    {
        "id": "prod_36", "nombre": "Papas Mayo / Parrilleras 2kg", "marca": "Chiloé Nativo",
        "categoria": "vegetariano", "precio": 2490, "unidad": "malla", "stock": 25.0, "sustituto_id": None,
        "descripcion": "Papas seleccionadas ideales para asar al rescoldo o hacer papas mayo.",
        "imagen_url": wm("Potatoes.jpg")
    },
    {
        "id": "prod_37", "nombre": "Zapallo Italiano Fresco", "marca": "Huerto del Maipo",
        "categoria": "vegetariano", "precio": 990, "unidad": "unidad", "stock": 22.0, "sustituto_id": "prod_05",
        "descripcion": "Zapallito tierno para cortar en láminas y grillar con aceite de oliva.",
        "imagen_url": wm("Zucchini-Whole.jpg")
    },
    {
        "id": "prod_38", "nombre": "Berenjena Morada Seleccionada", "marca": "Huerto del Maipo",
        "categoria": "vegetariano", "precio": 1290, "unidad": "unidad", "stock": 18.0, "sustituto_id": "prod_37",
        "descripcion": "Berenjena carnosa ideal para asar en rodajas con sal de mar y orégano.",
        "imagen_url": wm("Aubergine.jpg")
    },
    {
        "id": "prod_39", "nombre": "Salsa Barbecue Ahumada 350g", "marca": "El Quincho Gourmet",
        "categoria": "abarrote", "precio": 3290, "unidad": "frasco", "stock": 19.0, "sustituto_id": "prod_18",
        "descripcion": "Salsa BBQ espesa con notas de humo y miel para glasear costillares.",
        "imagen_url": wm("Barbecuesauces.jpg")
    },
    {
        "id": "prod_40", "nombre": "Limonada Casera Menta Jengibre 1.5L", "marca": "Guallarauco",
        "categoria": "bebida", "precio": 2790, "unidad": "botella", "stock": 20.0, "sustituto_id": "prod_19",
        "descripcion": "Bebida refrescante de limón natural con toque de menta fresca.",
        "imagen_url": wm("Homemade_Lemonade.jpg")
    }
]

catalogo_completo = {
    "tienda": "Parrilleros UTEM - Tienda Oficial Retail",
    "moneda": "CLP",
    "productos": productos_40
}

for r in [os.path.join(REPO_DIR, 'data/catalogo_tienda.json'), os.path.join(REPO_DIR, 'catalogo_tienda.json')]:
    with open(r, 'w', encoding='utf-8') as f:
        json.dump(catalogo_completo, f, indent=2, ensure_ascii=False)
    print(f"Catálogo actualizado en: {r} ({len(productos_40)} productos)")
