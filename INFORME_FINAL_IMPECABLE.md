# UNIVERSIDAD TECNOLÓGICA METROPOLITANA (UTEM)
## FACULTAD DE INGENIERÍA · DEPARTAMENTO DE INFORMÁTICA Y COMPUTACIÓN
### CARRERA: INGENIERÍA EN INFORMÁTICA · ASIGNATURA: LENGUAJES DE PROGRAMACIÓN

[LOGO_UTEM_PORTADA]

# INFORME FINAL: DESARROLLO MULTIPARADIGMA EN PYTHON DE UN COMPONENTE DE E-COMMERCE CON ASISTENCIA DE IA GENERATIVA
### Tarea 1: Tienda en Línea y Carrito Evento Especial ("Asado Parrillero")

**Estudiantes:**  
Malaquías González — RUT: 21.920.161-3  
Vicente Castro — RUT: [COMPLETAR DÍGITO FALTANTE: 22.21X.692-6]  
**Carrera:** Ingeniería en Informática  
**Docente de Cátedra:** Juan Pablo Elgueta  
**Equipo Docente de la Asignatura:** Roxana López, Javier Aranda, Leonardo Bravo, Juan Pablo Elgueta  
**Repositorio Oficial GitHub:** https://github.com/frogsillo/proyecto-lenguajes-utem  
**URL Tienda Shopify:** [INSERTAR AQUÍ TU URL REAL DE SHOPIFY, ej: https://parrilleros-utem.myshopify.com]  
**Semestre Académico:** Segundo Semestre 2026  
**Fecha de Entrega:** Domingo 29 de Noviembre de 2026  
**Santiago de Chile**

---

## ÍNDICE GENERAL DEL INFORME

*(Nota al estudiante: Antes de exportar a PDF o entregar, haz clic aquí en Word / LibreOffice Writer y selecciona Referencias → Tabla de contenido / Insertar → Sumario e Índice para generar la numeración automática de páginas).*

1. **Introducción**  
   1.1 Tema: Carrito Evento Especial sobre una tienda en línea  
   1.2 Justificación de la plataforma elegida (Shopify, Tiendanube y arquitectura acoplada Python)  
   1.3 Metodología de investigación y desarrollo: dos etapas, tres paradigmas y supervisión de IA  
   1.4 Estructura del informe  
2. **Marco Teórico**  
   2.1 Paradigma imperativo en Python  
   2.2 Paradigma orientado a objetos en Python  
   2.3 Paradigma funcional en Python  
   2.4 Inteligencia Artificial generativa, prompting y e-commerce  
3. **Etapa 1: Montaje de la Tienda**  
   3.1 Plataforma y configuración general  
   3.2 Elementos mínimos: catálogo de 40 productos y navegación, carrito y checkout, medios de pago en modo de prueba, identidad visual  
   3.3 Elementos recomendados y referenciales incorporados  
   3.4 Evidencias de funcionamiento (URLs y capturas de pantalla)  
   3.5 Decisiones de configuración justificadas  
4. **Etapa 2: Carrito Evento Especial**  
   4.1 Manual de reglas del carrito: cómo las define el equipo y cómo se las entrega a la IA  
   4.2 Modalidades de uso: automática (dimensionamiento exprés) e interactiva (parametrización y ajuste)  
   4.3 Integración con la tienda (API REST e intercambio de datos estructurados)  
5. **Desarrollo y Análisis por Paradigma**  
   5.1 Versión Imperativa (5.1.1 a 5.1.7)  
   5.2 Versión Orientada a Objetos (5.2.1 a 5.2.7)  
   5.3 Versión Funcional (5.3.1 a 5.3.7)  
   5.4 Comparación analítica de las tres versiones  
6. **Programa Ejecutable**  
   6.1 Requisitos de entorno e instalación  
   6.2 Instrucciones de uso en ambas modalidades (CLI y Web)  
   6.3 Verificación de paridad matemática (Suite formal de 6 pruebas unitarias)  
7. **Conclusiones**  
   7.1 Síntesis del proyecto  
   7.2 Comparación de los tres paradigmas en Python  
   7.3 Reflexión crítica sobre el uso y supervisión de agentes de IA  
   7.4 Proyecciones técnicas y profesionales  
8. **Referencias Bibliográficas (Norma APA 7ª Edición)**  
**Anexos (Evidencias de Respaldo)**  
   * **Anexo A. Registro Completo de Prompts:** Transcripción íntegra de los 27 prompts, fallas corregidas y guión de defensa.  
   * **Anexo B. Código Fuente Comentado y Enlace al Repositorio GitHub:** Enlaces directos al código completo y extractos comentados de las funciones críticas de las tres versiones.  
   * **Anexo C. Output Completo de las Ejecuciones de Prueba:** Salida verbatim de `unittest` y boletas oficiales ($91.866 CLP y $61.884 CLP).

---

## 1. INTRODUCCIÓN

### 1.1 Tema: Carrito Evento Especial sobre una tienda en línea
El comercio electrónico moderno ha transitado desde interfaces transaccionales centradas en la búsqueda individual de artículos hacia experiencias guiadas por el contexto de uso y las necesidades reales del consumidor. Cuando un usuario organiza una celebración masiva, como un asado familiar o universitario, el modelo tradicional de e-commerce introduce fricción operativa: el comprador debe estimar mentalmente los gramos de carne por asistente, calcular bolsas de carbón, contemplar alternativas vegetarianas y resolver manualmente quiebres de inventario o topes presupuestarios.

Frente a esta problemática, el presente proyecto diseña e implementa el **Carrito Evento Especial**, un componente aditivo e inteligente acoplado a una tienda virtual operativa, orientado a automatizar las compras de un evento específico: el **"Asado Parrillero"**. El sistema calcula raciones según el perfil de los comensales (adultos, niños y vegetarianos), detecta quiebres de inventario sustituyendo automáticamente cortes agotados por alternativas equivalentes, aplica promociones comerciales combinadas (*Combo Parrillero*) y optimiza activamente la compra frente a restricciones de presupuesto.

### 1.2 Justificación de la plataforma elegida (Shopify y arquitectura acoplada Python)
Para el desarrollo de la **Etapa 1** se seleccionó **Shopify** (complementada con un servidor demostrativo de arquitectura retail en Python en `servidor_tienda.py` para la demostración integrada en tiempo real de la **Etapa 2**). Shopify constituye el estándar líder internacional en comercio electrónico, permitiendo configurar en modo de prueba (*Development Store* gratuita para partners):
1. Catálogo estructurado de **40 productos parrilleros reales** importados masivamente mediante el esquema oficial `data/catalogo_shopify.csv`.
2. Gestión nativa de carrito de compras, inventario por SKU y pasarela de pagos académica en modo de prueba (*Bogus Gateway* / Sandbox) sin transacciones monetarias reales.
3. Desacoplamiento limpio entre los datos de la tienda (exportados en JSON/CSV) y los motores lógicos de Python de la Etapa 2, además de compatibilidad de despliegue en nube gratuita (Render.com / Railway).

### 1.3 Metodología de investigación y desarrollo
El proyecto se desarrolló en dos etapas consecutivas y complementarias:
1. **Etapa 1 (Montaje de Tienda Operativa):** Configuración sin programación en Shopify (catálogo de 40 productos con fotografías reales, navegación categorizada, buscador, carrito, medios de pago en modo de prueba e identidad visual corporativa *"Parrilleros UTEM"*), respaldada además por una interfaz demostrativa local para validar las integraciones recomendadas y referenciales (cuentas de usuario, cupones, reseñas verificadas, postventa RMA y analítica).
2. **Etapa 2 (Desarrollo Multiparadigma en Python):** Implementación del núcleo algorítmico del Carrito Evento Especial bajo tres paradigmas distintos: **Imperativo**, **Orientado a Objetos (POO)** y **Funcional**. El desarrollo fue asistido mediante prompting iterativo con Inteligencia Artificial generativa, auditando cada línea entregada por la IA, corrigiendo errores semánticos y verificando equivalencia matemática exacta entre las tres versiones.

### 1.4 Estructura del informe
El informe expone en el Capítulo 2 el marco teórico articulado con las unidades oficiales de la asignatura *Lenguajes de Programación* (Unidades 1 a 8) y bibliografía internacional; detalla en el Capítulo 3 la configuración y evidencias de la tienda virtual; presenta en el Capítulo 4 el manual de reglas de negocio y modalidades; analiza exhaustivamente en el Capítulo 5 cada paradigma con sus 9 prompts y reparaciones de IA; documenta en el Capítulo 6 la ejecución y pruebas automatizadas; sintetiza conclusiones y proyecciones en el Capítulo 7; lista la bibliografía APA 7 en el Capítulo 8; y adjunta los Anexos A, B y C como respaldo completo.

---

## 2. MARCO TEÓRICO

### 2.1 Paradigma imperativo en Python
El paradigma imperativo se sustenta teóricamente en la arquitectura de Von Neumann, en la cual el cómputo se modela como una sucesión determinista de instrucciones secuenciales que modifican el estado interno de la memoria mediante asignaciones destructivas (Sebesta, 2019). En Python, este estilo se concreta mediante variables mutables, estructuras modificables en caliente (listas y diccionarios) y estructuras explícitas de control de flujo (`for`, `while`, `if/elif/else`) (Van Rossum & Drake, 2024).

Como argumentan Gabbrielli y Martini (2023), la fortaleza del paradigma imperativo radica en su transparencia operativa y cercanía con el modelo de ejecución secuencial; sin embargo, su principal debilidad reside en los efectos colaterales (*side effects*) sobre estado compartido. La relación formulada por Wirth (*Algoritmos + Estructuras de Datos = Programas*) se verifica en la implementación imperativa del proyecto: el módulo recorre un catálogo cargado desde JSON y transforma listas y diccionarios mediante asignaciones paso a paso (Introducción, s. f.). Desde la semántica imperativa, cada variable se concibe como la cuádrupla *nombre-tipo-referencia-valor*, de modo que una instrucción como `corte_pref["stock"] -= kilos_vac` modifica el valor referenciado en el diccionario compartido dentro del *heap* (Semántica imperativa, s. f.).

Asimismo, conforme al modelo de datos de Python expuesto en la Unidad 8, las colecciones empleadas (`list` y `dict`) corresponden a **objetos mutables**, donde cada operación `items.append(...)` o reasignación interna altera la estructura conservando la misma identidad en memoria bajo el mecanismo de llamada por asignación (Datos en Python, s. f.; Paradigma funcional, s. f.).

### 2.2 Paradigma orientado a objetos en Python
La Programación Orientada a Objetos (POO) organiza el dominio del problema en una red de entidades discretas denominadas **objetos**, los cuales encapsulan tanto su estado interno (atributos protegidos) como sus operaciones permitidas (métodos) (Weisfeld, 2020). De acuerdo con Lutz (2013), Python implementa la POO mediante clases dinámicas que soportan herencia, polimorfismo dinámico (*duck typing*) y sobrecarga de operadores.

Para desacoplar reglas comerciales sin rigidizar el núcleo del sistema, la literatura destaca el uso de patrones de diseño como **Strategy**, el cual encapsula familias de algoritmos intercambiables detrás de una interfaz común (Gamma et al., 1994). Como expone Martin (2018) en los principios SOLID (*Open/Closed Principle*), el diseño permite incorporar nuevas promociones sin alterar la clase raíz `Carrito`.

En correspondencia directa con los contenidos de la asignatura, el tipo abstracto de datos (TAD) y el encapsulamiento se concretan en la clase `Producto`: su atributo `_stock` permanece oculto y solo se altera mediante el método `consumir_stock`, que valida existencias previo a mutar el estado (Introducción, s. f.). La herencia `ReglaComboParrillero(ReglaDescuento)` establece una relación *es-un*, mientras que `Carrito` agrega instancias de `ItemCarrito` y estrategias de descuento mediante una relación *tiene-un* (Introducción, s. f.). A su vez, la redefinición polimórfica de `calcular_descuento` materializa el **polimorfismo de inclusión**, las anotaciones genéricas `Tuple[...]` y `Dict[str, Producto]` ilustran el **polimorfismo paramétrico**, mientras el polimorfismo *ad hoc* se conceptualiza en el curso como la aplicación de un mismo nombre de operación a distintos tipos de datos (Introducción, s. f.; Parametrización, s. f.; Tipos de datos, s. f.).

### 2.3 Paradigma funcional en Python
El paradigma funcional concibe el software como la evaluación matemática de funciones puras, proscribiendo el estado mutable y los efectos secundarios (Abelson & Sussman, 1996). Bird (2014) señala que su propiedad medular es la **transparencia referencial**: una expresión puede sustituirse por su resultado en cualquier contexto sin alterar el comportamiento del programa, otorgando determinismo y facilidad de verificación formal.

Aunque Python es un lenguaje multiparadigma con orientación imperativa predominante, provee primitivas funcionales sólidas (Ramalho, 2022), tales como colecciones inmutables (`tuple`, `frozenset`), funciones de orden superior (`map()`, `filter()`), expresiones `lambda` y reducción mediante `functools.reduce()` (Chiusano & Bjarnason, 2014). Según la taxonomía oficial de tipos en Python de la Unidad 8, `tuple` y `float` son **objetos inmutables** cuyo valor no puede cambiar tras ser creados, obligando a que toda transformación genere una nueva identidad (`id()`) en memoria (Datos en Python, s. f.).

La oposición entre programación imperativa y declarativa se evidencia al contrastar los bucles mutadores de `procesar_carrito_imperativo` con el pipeline `calcular_pipeline_evento`, que especifica *qué* transformación debe calcularse sin describir asignaciones destructivas (Paradigma funcional, s. f.). Cada estructura resultante se representa como una tupla (constructor asimilable al producto cartesiano en la teoría de tipos), y las funciones operan como **objetos de primera clase** al ser pasadas como argumentos a `filter`, `map` y `reduce` (Tipos de datos, s. f.; Paradigma funcional, s. f.). El apunte teórico aborda igualmente conceptos complementarios como currificación y listas por comprensión; el núcleo funcional optó por composición pura de tuplas y funciones de orden superior, relegando las comprensiones de lista únicamente a la serialización final de la interfaz POO (Paradigma funcional, s. f.).

### 2.4 Inteligencia Artificial generativa, prompting y e-commerce
La incorporación de modelos de lenguaje de gran escala (LLMs) ha transformado el desarrollo de software. White et al. (2023) formalizan el *Prompt Engineering* como un conjunto de patrones para guiar la generación de código modular y pruebas automatizadas. No obstante, diversos estudios advierten que los LLMs exhiben sesgos estocásticos, tendencia a "alucinar" interfaces inexistentes y dificultades para mantener invariantes estrictas de negocio sin auditoría humana (Bubeck et al., 2023; Chen et al., 2021). En sistemas de comercio electrónico, donde un error aritmético altera precios o inventario, el ingeniero en informática asume un rol crítico de **supervisor técnico**, diseñando pruebas unitarias y corrigiendo desviaciones semánticas o paradigmáticas.

---

## 3. ETAPA 1: MONTAJE DE LA TIENDA

### 3.1 Plataforma y configuración general
Se configuró la tienda virtual **"Parrilleros UTEM - Supermercado del Asado"** sobre **Shopify Partners** (tienda de desarrollo gratuita, configurada sin programación mediante importación CSV oficial `data/catalogo_shopify.csv`), complementada con una interfaz web demostrativa local y desplegable en Render (`servidor_tienda.py`) para ejecutar en vivo los cálculos de la Etapa 2. La moneda base se fijó en **Pesos Chilenos (CLP)**, con gestión centralizada de inventario por SKU.

### 3.2 Elementos mínimos obligatorios
1. **Catálogo de 40 Productos y Navegación:** Se estructuró un catálogo ampliado y realista de **40 productos parrilleros reales** (`prod_01` a `prod_40`) con fotografías reales verificadas y categorías claras:
   * *Carnes y Embutidos (12 SKUs):* Incluye Lomo Vetado Vacuno ($14.990/kg, stock crítico: 3.0 kg), Sobrecostilla Vacuno ($9.990/kg, stock: 15.0 kg), Chorizo Parrillero Artesanal ($4.990/pack, stock: 20 packs), Entraña Vacuno Nacional ($18.990/kg), Punta Picana ($12.990/kg), Longaniza de Chillán ($5.490/pack), Filete Grillé ($21.990/kg), Costillar de Cerdo BBQ ($8.990/kg), Pechuga de Pollo ($5.490/kg), Bife Ancho Ribeye ($17.990/kg), Chuletas de Cordero ($15.990/kg), Costillar Entero Crudo ($7.990/kg), Tocino Ahumado ($3.890/pack) y Hamburguesa Vacuno ($5.290/pack).
   * *Vegetariano y Guarniciones (11 SKUs):* Hamburguesa de Lentejas/Garbanzos ($3.990/pack), Pimiento Morrón Rojo ($1.200/u), Queso Provolone para Parrilla ($3.990/u), Champiñones Portobello ($2.490/bandeja), Choclos Dulces ($1.990/malla), Palta Hass ($4.990/malla), Tomates Limachinos ($2.190/malla), Cebolla Morada ($1.590/malla), Papas Parrilleras ($2.490/malla), Zapallo Italiano ($990/u) y Berenjena Morada ($1.290/u).
   * *Carbón y Fuego (3 SKUs):* Carbón Vegetal Espino 2.5kg ($3.500/bolsa), Carbón Quebracho Blanco 4kg ($5.990/bolsa) y Briketas y Encendido Rápido 3kg ($4.290/caja).
   * *Sales, Panadería y Abarrotes (7 SKUs):* Sal Parrillera Gruesa 1kg ($1.500/bolsa), Chimichurri Artesanal ($2.990/frasco), Pebre Chileno Artesanal ($2.290/frasco), Marraqueta Fresca 6u ($1.690/bolsa), Pan de Ajo ($2.690/pack), Baguette Artesanal ($1.490/u) y Salsa Barbecue Ahumada ($3.290/frasco).
   * *Bebidas y Refrescos (5 SKUs):* Bebida Gaseosa 2.5L ($2.500/botella), Jugo Natural Naranja 1.5L ($2.990/botella), Agua Mineral con Gas 1.6L ($1.490/botella), Cerveza Sin Alcohol 0.0% ($1.990/botella) y Limonada Casera Menta Jengibre ($2.790/botella).
2. **Carrito y Checkout:** Carrito lateral (*drawer*) siempre accesible y editable, cálculo automático de despacho gratuito sobre $50.000 CLP, desglose de IVA 19% incluido, aplicación en vivo del descuento *Combo Parrillero (-10%)* y soporte para códigos promocionales (`BIENVENIDA10`, `UTEM2026`, `ENVIOGRATIS`).
3. **Medios de Pago en Modo de Prueba:** Pasarela configurada en Shopify mediante **Bogus Gateway** (modo de prueba) y complementada en la tienda demostrativa con selección multimétodo Sandbox: Tarjeta Crédito/Débito (1, 3 o 6 cuotas sin interés), Transferencia Bancaria Electrónica y Billeteras Digitales (Google Pay / Apple Pay / PayPal) bajo sellos simulados SSL/TLS y PCI-DSS.
4. **Identidad Visual:** Tema limpio de alta conversión (verde retail `#00843D`, neutros oscuros `#111827`, acentos parrilleros `#C92A2A` y tipografía moderna `Inter`), asegurando coherencia cromática y lectura responsiva en escritorio y móvil.

### 3.3 Elementos recomendados y referenciales incorporados
* **Gestión de Usuarios y Cuentas (Estilo Falabella):** Soporte dual de compra como invitado (*Guest Checkout*) o mediante cuenta registrada / acceso Google en 1 clic, otorgando cupón automático `BIENVENIDA10` y acumulación de puntos de fidelización, historial de órdenes y lista de deseos (*Wishlist*).
* **Reseñas y Prueba Social:** Calificación con estrellas y opiniones de compradores verificados en fichas de producto, con formulario interactivo de publicación.
* **Control de Stock y Postventa (Backend Admin Simulado):** Alertas visuales de inventario crítico (`⚠️ Stock Crítico: 3.0 kg`), mapeo de sustitutos en JSON (`sustituto_id`), panel administrativo con control por roles (*Administrador, Bodega, Atención al Cliente*), actualización de estados de pedido (*Recibido → En Preparación → Enviado → Entregado*), emisión de código de rastreo logístico y solicitud de devolución/reembolso (RMA).
* **Elementos Referenciales Documentados:** Tablero analítico con métricas clave e instrumentación GA4, cumplimiento de privacidad Ley 19.628 / GDPR, simuladores conceptuales ERP/CRM/Email Marketing y posicionamiento SEO técnico con metadatos OpenGraph y endpoint real `GET /sitemap.xml`.

### 3.4 Evidencias de funcionamiento (URLs y capturas de pantalla)
* **URL Tienda Shopify (Etapa 1):** `[PEGAR AQUÍ TU ENLACE REAL DE SHOPIFY, ej: https://parrilleros-utem.myshopify.com]`
* **URL Servidor Local / Cloud (Etapa 2 Integrada):** `http://localhost:8000` (desplegable gratuitamente en Render.com mediante `render.yaml` y `Procfile`).
* **Repositorio GitHub con Código Fuente:** `https://github.com/frogsillo/proyecto-lenguajes-utem`

> **[AÑADIR CAPTURA 1 AQUÍ]:** Toma un pantallazo del panel de **Productos en Shopify Admin** (o de la portada pública de tu tienda Shopify) donde se vean los productos importados desde `data/catalogo_shopify.csv` con sus precios en CLP y fotografías reales.  
> *Figura 1. Catálogo oficial importado y configurado en la plataforma Shopify (Etapa 1).*

> **[AÑADIR CAPTURA 2 AQUÍ]:** Toma un pantallazo de **Configuración → Pagos en Shopify** mostrando activada la pasarela de pruebas **Bogus Gateway** (o un checkout simulado completado en Shopify).  
> *Figura 2. Pasarela de pagos en modo de prueba configurada en Shopify.*

> **[AÑADIR CAPTURA 3 AQUÍ]:** Toma un pantallazo de la vista principal de **`http://localhost:8000`** mostrando el header con el buscador, la barra promocional (`BIENVENIDA10`), el banner Hero y los primeros productos del catálogo de 40 artículos con sus fotos reales de alimentos.  
> *Figura 3. Interfaz web integrada "Parrilleros UTEM" con el catálogo de 40 productos y fotografías reales.*

> **[AÑADIR CAPTURA 4 AQUÍ]:** Haz clic en el botón rojo **"🔥 Armar Asado IA"** en `http://localhost:8000`, presiona **"⚡ Calcular Propuesta con Python"** y toma un pantallazo del diagnóstico calculado por el backend Python (`$91.866 CLP`).  
> *Figura 4. Modal del Carrito Evento Especial conectado vía POST /api/carrito-evento al motor multiparadigma en Python.*

> **[AÑADIR CAPTURA 5 AQUÍ]:** Toma un pantallazo del **Carrito Lateral (Drawer)** abierto con los productos cargados, mostrando el descuento Combo Parrillero (`-10%`) y la aplicación de un cupón (`BIENVENIDA10` o `UTEM2026`), o del **Comprobante Sandbox Finalizado**.  
> *Figura 5. Carrito de compras con cálculo dinámico de descuentos, cupones y checkout sandbox multimétodo.*

> **[AÑADIR CAPTURA 6 AQUÍ]:** Haz clic arriba a la izquierda en **"⚙️ Panel Admin / Bodega (Backend)"** y toma un pantallazo mostrando el control de inventario, estados de pedido/tracking RMA o el tablero analítico GA4.  
> *Figura 6. Panel administrativo de gestión operativa, inventario, postventa RMA y analítica referencial.*

### 3.5 Decisiones de configuración justificadas
1. **Modelado Monetario sin Centavos (CLP):** Dado que el sistema monetario chileno no opera con fracciones decimales de peso, tanto la tienda como los tres motores en Python redondean sus resultados financieros al entero más próximo (`float(round(monto))`), eliminando desviaciones de punto flotante IEEE 754 y garantizando compatibilidad con pasarelas locales.
2. **Quiebre Inducido de Stock (3.0 kg):** Se fijó intencionadamente el inventario del corte estrella *Lomo Vetado Vacuno* (`prod_01`) en `3.0 kg` para garantizar que eventos de tamaño medio (ej. 10 adultos y 4 niños = `4.10 kg` de carne) detonen obligatoriamente la regla de sustitución hacia *Sobrecostilla* (`prod_02`).
3. **Estandarización de SKUs y Exportación Shopify:** Mantener los identificadores `prod_01` a `prod_40` alineados entre `catalogo_tienda.json` y `data/catalogo_shopify.csv` asegura que la integración sea completamente aditiva sin modificar la lógica de la tienda base.

---

## 4. ETAPA 2: CARRITO EVENTO ESPECIAL

### 4.1 Manual de reglas del carrito: cómo las define el equipo y cómo se las entrega a la IA
El equipo especificó formalmente cuatro reglas comerciales y algorítmicas antes de redactar los prompts para la IA:
1. **Dimensionamiento Paramétrico de Raciones:**
   * *Carne Vacuna:* `0,35 kg` por adulto y `0,15 kg` por niño (`Kilos = adultos * 0.35 + ninos * 0.15`).
   * *Choripanes:* `1` chorizo por comensal carnívoro en packs indivisibles de `5` unidades (`Packs = ceil((adultos + ninos) / 5.0)`).
   * *Menú Vegetariano:* `1` pack de hamburguesas de legumbres (`prod_04`) y `1` pimiento morrón (`prod_05`) por cada asistente vegetariano.
   * *Carbón Vegetal:* `1` bolsa de 2,5 kg cada `3 kg` de carne vacuna (`Bolsas = ceil(Kilos / 3.0)`).
   * *Sal Parrillera:* `1` bolsa de 1 kg obligatoria si el total de personas supera los `5` comensales.
   * *Bebidas:* `0,5 L` por asistente en botellas familiares de `2,5 L` (`Botellas = ceil((Total * 0.5) / 2.5)`).
2. **Quiebre de Stock y Sustitución Automática:** Si la demanda supera el stock del corte preferido, se consume todo el disponible y el saldo faltante se deriva automáticamente al SKU sustituto registrado en `sustituto_id`.
3. **Promoción Comercial 'Combo Parrillero':** Si el carrito incluye simultáneamente ítems de categoría `carnico`, carbón (`prod_06`) y sal (`prod_07`), aplica un **10% de descuento** sobre la suma de dichos subtotales, redondeado a entero CLP.
4. **Gestión Activa del Presupuesto:** Ante un sobregiro respecto a `presupuesto_maximo`, el motor ejecuta secuencialmente tres ajustes: (A) degrada Lomo Vetado a Sobrecostilla, (B) reduce bebidas a 1 botella mínima, y (C) reduce embutidos a 1 pack esencial, registrando cada ajuste en la boleta. Para el caso oficial de 16 comensales con tope `$45.000 CLP`, los tres paradigmas convergen en **`$61.884 CLP`**.

### 4.2 Modalidades de uso
* **Modalidad Automática:** Dimensiona el evento completo solicitando únicamente la cantidad total de personas (ej. `"para 10 personas"`), proyectando 80% adultos, 20% niños y un presupuesto de referencia.
* **Modalidad Interactiva:** Solicita por teclado el desglose exacto de adultos, niños, vegetarianos, presupuesto y corte favorito (en CLI mediante `main.py` y en Web mediante el asistente IA).
* **Modalidad Defensa Académica:** Ejecuta el caso de prueba oficial (`10 adultos, 4 niños, 2 vegetarianos`), imprime el cuadro comparativo *Side-by-Side* y corre las 6 pruebas de equivalencia unitarias.

### 4.3 Integración con la tienda
La integración es **aditiva**: los módulos Python consumen el catálogo `catalogo_tienda.json` (sincronizado con el CSV exportado a Shopify) y responden en vivo a peticiones JSON enviadas desde el navegador hacia `POST /api/carrito-evento`, sin acoplarse ni reescribir el código fuente de la plataforma e-commerce.

---

## 5. DESARROLLO Y ANÁLISIS POR PARADIGMA

### 5.1 Versión Imperativa (`src/imperativo/carrito_imperativo.py`)
#### 5.1.1 Prompt de especificación
> *"Actúa como desarrollador Full-Stack Senior. Necesito programar el Carrito Evento Especial para un asado en Python bajo un enfoque 100% imperativo. Los productos deben leerse desde `catalogo_tienda.json` para simular la base de datos de la tienda. El flujo debe ser estrictamente secuencial, utilizando variables mutables, listas modificadas con `.append()`, bucles `for` y sentencias condicionales `if/elif`. Debe incluir cálculo de raciones, sustitución por quiebre de stock, descuento por combo y ajuste de presupuesto."*

#### 5.1.2 Secuencia de prompts utilizados
* **3 Prompts Iniciales:** Prompt 1 (arquitectura secuencial e integración JSON), Prompt 2 (estado mutable e inventario) y Prompt 3 (fórmulas lineales de raciones).
* **3 Prompts para Completar el Código:** Prompt 4 (quiebre de stock `if/else` y sustitución), Prompt 5 (banderas booleanas de promoción) y Prompt 6 (`math.ceil` en packs).
* **3 Prompts Finales:** Prompt 7 (gestión activa iterativa del presupuesto), Prompt 8 (menú de consola) y Prompt 9 (redondeo financiero a enteros CLP).

#### 5.1.3 Análisis exhaustivo del código generado
La lógica se articula de forma procedural en `procesar_carrito_imperativo`. Los objetos `catalogo`, `evento` e `items` son **tipos mutables** en Python (`dict` y `list`); sus nombres locales se ligan en el registro de activación de la función, mientras los valores compuestos residen en el *heap* y se acceden por referencia (Semántica imperativa, s. f.; Unidades de programas, s. f.; Control de datos, s. f.; Datos en Python, s. f.). La función anidada `calcular_propuesta` genera un registro de activación propio bajo resolución de nombres léxica (modelo LEGB de Python), aspecto que el equipo contrasta críticamente frente a la inclusión referencial de Python en listados históricos de alcance dinámico (Control de datos, s. f.).

#### 5.1.4 Análisis de la operación en ejecución
Sobre el dataset oficial (10 adultos, 4 niños, 2 vegetarianos, presupuesto `$120.000`): calcula `4.10 kg` de carne vacuna, agota los `3.0 kg` de Lomo Vetado (`$44.970`) y deriva `1.10 kg` a Sobrecostilla (`$10.989`); suma 3 packs de chorizos (`$14.970`), menú vegetariano (`$10.380`), carbón (`$7.000`), sal (`$1.500`) y bebidas (`$10.000`). Resulta un subtotal neto de **`$99.809 CLP`**, un descuento Combo Parrillero del 10% equivalente a **`-$7.943 CLP`** y un total a pagar de **`$91.866 CLP`**.

#### 5.1.5 Ajustes a reglas que no se ejecutan correctamente
* **Problema:** Truncamiento de packs cerrados de choripanes por división entera (`//`).
* **Código erróneo generado por la IA:**
```python
# ERROR: División entera trunca y deja comensales sin ración
packs_chorizo = total_carnivoros // 5  # 14 // 5 = 2 packs (10 unidades)
```
* **Prompt de corrección:** *"El cálculo de chorizos es erróneo porque 14 // 5 da 2 packs (10 chorizos), dejando a 4 comensales sin comida. Aplica math.ceil((adultos + ninos) / 5.0) para asegurar 3 packs."*
* **Código corregido:**
```python
packs_chorizo = math.ceil(total_carnivoros / 5.0)  # 14 / 5.0 -> math.ceil(2.8) = 3 packs
```
Desde la teoría de tipos de datos, la división entera trunca el cociente entre enteros; la solución combina conversión implícita a coma flotante (*coerción*) y redondeo superior explícito (Tipos de datos, s. f.).

#### 5.1.6 Reparaciones cuando la IA "delira" o no cumple lo solicitado
* **Delirio de la IA:** Exclusión de los chorizos del Combo Parrillero porque la IA asumió que "carne" solo aplicaba al vacuno, cobrando `$1.497 CLP` adicionales al cliente.
* **Prompt de reparación:** *"La regla del combo aplica 10% sobre toda la categoría cárnica consumida, incluyendo al chorizo parrillero (prod_03). Suma su subtotal a la base del descuento y redondea el monto a entero CLP."*
* **Código corregido:**
```python
subtotal_combo = subtotal_carne_vacuna + subtotal_chorizo + subtotal_carbon + subtotal_sal
descuento_combo = float(round(subtotal_combo * 0.10))
```

#### 5.1.7 Evidencias y output
Verificado en terminal: Subtotal `$99.809 CLP`, Descuento `-$7.943 CLP`, Total **`$91.866 CLP`**.

---

### 5.2 Versión Orientada a Objetos (`src/poo/`)
#### 5.2.1 Prompt de especificación
> *"Diseña la versión del Carrito Evento Especial bajo el paradigma Orientado a Objetos en Python. Modela las entidades del dominio: `Producto`, `ItemCarrito` y `Carrito`. Protege el stock mediante encapsulamiento y métodos internos `consumir_stock()`. Aplica el patrón de diseño Strategy mediante una clase abstracta `ReglaDescuento` para que el carrito aplique promociones de forma polimórfica sin acoplamiento."*

#### 5.2.2 Secuencia de prompts utilizados
* **3 Prompts Iniciales:** Prompt 10 (diseño de dominio y SRP), Prompt 11 (encapsulamiento de `_stock`) y Prompt 12 (entidad `ItemCarrito`).
* **3 Prompts para Completar:** Prompt 13 (interfaz abstracta `ReglaDescuento`), Prompt 14 (estrategia concreta `ReglaComboParrillero`) y Prompt 15 (servicio `PlanificadorAsadoPOO`).
* **3 Prompts Finales:** Prompt 16 (serialización común de boleta), Prompt 17 (alineación de categoría cárnica) y Prompt 18 (soporte multimodal).

#### 5.2.3 Análisis exhaustivo del código generado
Separa las entidades del dominio (`modelos.py`) de la orquestación (`carrito_poo.py`). `Producto` protege `_stock` garantizando invariantes de bodega mediante `consumir_stock()`. La clase abstracta `ReglaDescuento(ABC)` y su subclase `ReglaComboParrillero` implementan el patrón *Strategy* con **polimorfismo de inclusión** y relación *es-un*, mientras `Carrito` compone ítems y estrategias bajo una relación *tiene-un* (Introducción, s. f.).

#### 5.2.4 Análisis de la operación en ejecución
Instancia los objetos de inventario desde JSON y delega la planificación entre entidades, produciendo los mismos 8 ítems y exactamente **`$91.866 CLP`**.

#### 5.2.5 Ajustes a reglas que no se ejecutan correctamente
* **Problema:** Mutación persistente de los objetos `Producto` en memoria al reintentar simulaciones de presupuesto.
* **Código erróneo generado por la IA:**
```python
# ERROR: Reutiliza instancias cuyo _stock ya quedó en 0.0
if carrito.calcular_total() > presupuesto:
    carrito_ajustado = planificador.armar_plan("prod_02")
```
* **Prompt de corrección:** *"Las instancias Producto mantienen su _stock mutado entre simulaciones. Implementa simular_plan() reconstruyendo un mapa limpio e independiente por intento."*
* **Código corregido:**
```python
def simular_plan(self, corte_id, botellas=None, packs_chori=None):
    mapa_aislado = self.construir_mapa_productos(self.ruta_catalogo)
    # Ejecuta la simulación sobre instancias frescas en el heap
```
Bajo el mecanismo único de **llamada por asignación** de Python (Datos en Python, s. f.; Parametrización, s. f.), los objetos mutables comparten identidad en el *heap*; reconstruir `mapa_aislado` aísla cada grafo y permite recuperar los objetos previos por cuenta de referencias (Control de datos, s. f.).

#### 5.2.6 Reparaciones cuando la IA delira
* **Delirio de la IA:** Error de referencia circular (`ImportError` / `NameError`) al tipar `carrito: Carrito` dentro de `ReglaDescuento` antes de declarar la clase `Carrito`.
* **Prompt de reparación:** *"Evita la referencia adelantada fallida utilizando anotación diferida como cadena `'Carrito'` en el método abstracto."*
* **Código corregido:**
```python
class ReglaDescuento(ABC):
    @abstractmethod
    def calcular_descuento(self, carrito: "Carrito") -> Tuple[float, str]:
        pass
```

#### 5.2.7 Evidencias y output
Verificado en terminal: 8 ítems, total **`$91.866 CLP`**.

---

### 5.3 Versión Funcional (`src/funcional/carrito_funcional.py`)
#### 5.3.1 Prompt de especificación
> *"Implementa el Carrito Evento Especial bajo el paradigma de programación funcional en Python. Prohíbe el uso de clases con estado mutable, listas modificadas con `.append()` y bucles `for` tradicionales. Utiliza tuplas inmutables (`tuple`), funciones puras con transparencia referencial y funciones de orden superior (`filter`, `map`, `reduce`) para transformar los datos y calcular los totales."*

#### 5.3.2 Secuencia de prompts utilizados
* **3 Prompts Iniciales:** Prompt 19 (inmutabilidad con `tuple`), Prompt 20 (búsqueda pura con `filter()`) y Prompt 21 (constructores puros).
* **3 Prompts para Completar:** Prompt 22 (sustitución pura de stock), Prompt 23 (evaluación con `any(map(...))` y `reduce()`) y Prompt 24 (composición de pipeline).
* **3 Prompts Finales:** Prompt 25 (eliminación de mutadores), Prompt 26 (paridad matemática exacta) y Prompt 27 (interoperabilidad).

#### 5.3.3 Análisis exhaustivo del código generado
Opera como un pipeline puro (`calcular_pipeline_evento`). Emplea exclusivamente tuplas inmutables (`Tuple`), garantizando que cada operación produzca un nuevo objeto en memoria sin alterar las estructuras de entrada (Datos en Python, s. f.). Funciones como `resolver_insumos` satisfacen la **transparencia referencial**, mientras `filter`, `map` y `reduce` reciben lambdas y funciones puras como **objetos de primera clase** (Paradigma funcional, s. f.).

#### 5.3.4 Análisis de la operación en ejecución
Evalúa los datos de forma determinista y sin efectos secundarios, retornando exactamente **`$91.866 CLP`**.

#### 5.3.5 Ajustes a reglas que no se ejecutan correctamente
* **Problema:** Error de indentación crítica en `resolver_insumos()` (el `return` quedó anidado dentro de `if total_personas > 5`, devolviendo `None` para $\le 5$ personas) sumado al uso indebido de listas mutables con `.append()`.
* **Código erróneo generado por la IA:**
```python
# ERROR: Mutabilidad con listas y retorno condicional defectuoso
items = []
if kilos_carne > 0:
    items.append(item_carbon)
if total_personas > 5:
    items.append(item_sal)
    return tuple(items)  # Retorna None si total_personas <= 5
```
* **Prompt de corrección:** *"Corrige el retorno de resolver_insumos() fuera del condicional y elimina todas las listas [] y llamadas .append(). Usa concatenación inmutable de tuplas (+)."*
* **Código corregido:**
```python
def resolver_insumos(catalogo: Tuple[Dict[str, Any], ...], kilos_carne: float, total_personas: int) -> Tuple[Dict[str, Any], ...]:
    items: Tuple[Dict[str, Any], ...] = ()
    if kilos_carne > 0:
        items = items + (crear_item(...),)
    if total_personas > 5:
        items = items + (crear_item(...),)
    return items
```

#### 5.3.6 Reparaciones cuando la IA delira
* **Delirio de la IA:** Inserción de un bucle acumulador imperativo (`for item in items: total += item['subtotal']`) dentro del código funcional.
* **Prompt de reparación:** *"Reemplaza el bucle acumulador imperativo por functools.reduce con una expresión lambda pura."*
* **Código corregido:**
```python
subtotal_general = round(reduce(lambda acc, it: acc + it["subtotal"], todos_los_items, 0.0), 2)
```

#### 5.3.7 Evidencias y output
Verificado en terminal: 8 ítems inmutables, total **`$91.866 CLP`**.

---

### 5.4 Comparación analítica de las tres versiones

| Criterio de Comparación | Paradigma Imperativo | Paradigma Orientado a Objetos (POO) | Paradigma Funcional |
| :--- | :--- | :--- | :--- |
| **Manejo de Estado** | Estado mutable en diccionarios y variables locales en caliente. | Estado encapsulado en atributos protegidos (`_stock`). | Inmutabilidad estricta mediante tuplas (`tuple`) y objetos nuevos. |
| **Control de Flujo** | Procedural secuencial con bucles `for` e `if/elif/else`. | Envío polimórfico de mensajes entre entidades. | Pipeline declarativo por composición de funciones puras. |
| **Efectos Secundarios** | Frecuentes (muta el inventario compartido en memoria). | Controlados y acotados al interior de métodos de entidad. | **Nulos** (transparencia referencial absoluta). |
| **Cálculo de Promociones** | Banderas booleanas (`flags`) y acumuladores manuales. | Patrón **Strategy** con polimorfismo de inclusión (`ReglaDescuento`). | Predicados puros con `filter()`, `map()` y `functools.reduce()`. |
| **Memoria y Datos (Python U.8)** | Muta la misma identidad `id()` en objetos `list` y `dict`. | Grafos aislados en *heap*; paso por asignación de referencias. | Crea nuevas identidades `id()` por concatenación de `tuple` inmutable. |
| **Tipado y Polimorfismo** | Tipado dinámico y fuerte (`dict`, `list`, `float`). | Polimorfismo de inclusión y paramétrico (`Dict[str, Producto]`). | Polimorfismo paramétrico (`Tuple[Dict[str, Any], ...]`). |
| **Total Caso Oficial Base** | **$91.866 CLP** | **$91.866 CLP** | **$91.866 CLP** |
| **Total Presupuesto ($45.000)** | **$61.884 CLP** | **$61.884 CLP** | **$61.884 CLP** |

---

## 6. PROGRAMA EJECUTABLE

### 6.1 Requisitos de entorno e instalación
* **Sistema Operativo:** Multiplataforma (Linux, Windows, macOS).
* **Entorno:** Python 3.8 o superior (verificado en Python 3.12).
* **Dependencias Externas:** **Ninguna**. Implementado al 100% sobre la biblioteca estándar de Python (`json`, `math`, `functools`, `abc`, `unittest`, `http.server`).

### 6.2 Instrucciones de uso en ambas modalidades (CLI y Web)
1. **Clonar repositorio y ejecutar el demostrador CLI:**
   ```bash
   git clone https://github.com/frogsillo/proyecto-lenguajes-utem.git
   cd proyecto-lenguajes-utem
   python3 main.py
   ```
   Opciones disponibles: `[1] Modo Interactivo`, `[2] Modo Automático`, `[3] Modo Defensa Académica` (Side-by-Side y tests), `[4] Tienda Web en Vivo`.
2. **Iniciar el servidor web integrado (Etapa 1 + Etapa 2):**
   ```bash
   python3 servidor_tienda.py
   ```
   Abrir `http://localhost:8000` en el navegador.

### 6.3 Verificación de paridad matemática (Suite formal de 6 pruebas unitarias)
Ejecución mediante:
```bash
python3 -m unittest tests/test_equivalencia.py -v
```
Las 6 pruebas validan de manera automatizada: paridad de 8 ítems (`test_paridad_cantidad_de_items`), subtotal de `$99.809 CLP` (`test_paridad_subtotal_neto`), descuento de `$7.943 CLP` (`test_paridad_descuento_promocion`), total base de **`$91.866 CLP`** (`test_paridad_total_final`), sustitución de Lomo Vetado por Sobrecostilla (`test_paridad_regla_sustitucion_stock`) y convergencia presupuestaria en **`$61.884 CLP`** ante un tope de `$45.000` (`test_paridad_optimizacion_activa_presupuesto`).

---

## 7. CONCLUSIONES

### 7.1 Síntesis del proyecto
El equipo cumplió integralmente los objetivos de la Tarea 1, acoplando de manera aditiva un motor multiparadigma de Carrito Evento Especial en Python sobre una tienda e-commerce real configurada en Shopify e integrada mediante una interfaz web demostrable de 40 productos.

### 7.2 Comparación de los tres paradigmas en Python
Python demostró una notable flexibilidad multiparadigma:
1. El estilo **imperativo** agiliza el prototipado inicial, pero la mutabilidad compartida bajo llamada por asignación dificulta el aislamiento de errores.
2. El enfoque **orientado a objetos** ofrece la mejor arquitectura empresarial mediante encapsulamiento del estado y desacoplamiento por patrones como *Strategy*.
3. El paradigma **funcional** entrega el mayor rigor formal y previsibilidad financiera, eliminando efectos colaterales al trabajar sobre colecciones inmutables y funciones de primera clase.

Desde la perspectiva conceptual de la asignatura, la solución imperativa materializa la ecuación de Wirth sobre estructuras mutables (Introducción, s. f.; Datos en Python, s. f.); la versión POO concreta el tipo abstracto de datos, el encapsulamiento y el polimorfismo de inclusión (Introducción, s. f.); y la funcional aplica transparencia referencial, funciones de orden superior y tuplas inmutables (Paradigma funcional, s. f.; Tipos de datos, s. f.).

### 7.3 Reflexión crítica sobre el uso y supervisión de agentes de IA
La experiencia comprobó que la IA generativa acelera sustancialmente la escritura de código, pero carece de comprensión contextual sobre invariantes financieras y pureza paradigmática. Fue estrictamente necesaria la auditoría humana del equipo para corregir truncamientos por división entera, dependencias circulares, retornos mal indentados en funciones puras y exclusiones indebidas en promociones.

### 7.4 Proyecciones técnicas y profesionales
A futuro se proyecta empaquetar el núcleo funcional como microservicio *serverless* conectado directamente mediante *Webhooks* transaccionales de Shopify para automatizar pedidos de eventos en producción real.

---

## 8. REFERENCIAS BIBLIOGRÁFICAS (NORMA APA 7ª EDICIÓN)

Abelson, H., y Sussman, G. J. (1996). *Structure and interpretation of computer programs* (2a ed.). MIT Press.

Bird, R. (2014). *Thinking functionally with Haskell*. Cambridge University Press. https://doi.org/10.1017/CBO9781316092415

Bubeck, S., Chandrasekaran, V., Eldan, R., Kamar, E., Koch, E., Lee, Y. T., Li, Y., Liang, Y., Santurkar, S., Selke, A., Singh, H., Song, S., Vanchinathan, H. P., Wang, H., y Zhang, E. (2023). Sparks of artificial general intelligence: Early experiments with GPT-4. *ArXiv*. https://doi.org/10.48550/arXiv.2303.12712

Chen, M., Tworek, J., Jun, H., Yuan, Q., Pinto, H. P. de O., Kaplan, J., Edwards, H., Burda, Y., Joseph, N., Brockman, G., Ray, A., Puri, R., Krueger, G., Petrov, M., Rimbach, H., Hallacy, C., Joshi, P., Newman, P., Chess, J., ... Zaremba, W. (2021). Evaluating large language models trained on code. *ArXiv*. https://doi.org/10.48550/arXiv.2107.03374

Chiusano, P., y Bjarnason, R. (2014). *Functional programming in Scala*. Manning Publications.

Control de datos. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 6].

Datos en Python. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 8].

Gabbrielli, M., y Martini, S. (2023). *Programming languages: principles and paradigms* (2a ed.). Springer. https://doi.org/10.1007/978-3-031-34144-1

Gamma, E., Helm, R., Johnson, R., y Vlissides, J. (1994). *Design patterns: elements of reusable object-oriented software*. Addison-Wesley.

Introducción. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 1].

Lutz, M. (2013). *Learning Python* (5a ed.). O'Reilly Media.

Martin, R. C. (2018). *Clean architecture: a craftsman's guide to software structure and design*. Prentice Hall.

Paradigma funcional. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 7].

Parametrización. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 5].

Ramalho, L. (2022). *Fluent Python: clear, concise, and effective programming* (2a ed.). O'Reilly Media.

Sebesta, R. W. (2019). *Concepts of programming languages* (12a ed.). Pearson Education.

Semántica imperativa. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 2].

Tipos de datos. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 3].

Unidades de programas. (s. f.). [Apunte de la asignatura Lenguajes de Programación, unidad 4].

Van Rossum, G., y Drake, F. L. (2024). *Python 3.12 reference manual*. Python Software Foundation. https://docs.python.org/3/reference/

Weisfeld, M. (2020). *The object-oriented thought process* (5a ed.). Addison-Wesley Professional.

White, J., Fu, Q., Hays, S., Sandborn, M., Olea, C., Gilbert, H., Elnashar, A., Spencer-Smith, J., y Schmidt, D. C. (2023). A prompt pattern catalog to enhance prompt engineering with ChatGPT. *ArXiv*. https://doi.org/10.48550/arXiv.2302.11382

---

# ANEXOS (EVIDENCIAS DE RESPALDO)

## ANEXO A. REGISTRO COMPLETO DE PROMPTS Y SUPERVISIÓN DE IA

**Asignatura:** Lenguajes de Programación · **Carrera:** Ingeniería en Informática · **Institución:** Universidad Tecnológica Metropolitana (UTEM)

### A.1 Paradigma Imperativo (Prompts 1 al 9)
* **Prompt 1 (Inicial - Arquitectura):** "Actúa como desarrollador Full-Stack Senior. Necesito implementar la lógica de un Carrito Evento Especial ('Asado Parrillero') en Python siguiendo un estilo 100% imperativo. Los datos deben desacoplarse en `catalogo_tienda.json`. Organiza el flujo secuencial con variables mutables."
* **Prompt 2 (Inicial - Estado Mutable):** "Diseña la mutación directa del inventario del catálogo mientras se procesa el evento, acumulando líneas en la lista mutable `items_carrito`."
* **Prompt 3 (Inicial - Raciones):** "Escribe las fórmulas procedurales: 350g de vacuno por adulto, 150g por niño, chorizos en packs de 5 u., menú vegetariano, carbón 2.5 kg cada 3 kg de carne y bebidas 0.5L por persona."
* **Prompt 4 (Desarrollo - Quiebre de Stock):** "Genera el bloque condicional imperativo para el quiebre de stock del Lomo Vetado (3.0 kg): fija stock en 0.0 y deriva kilos faltantes al sustituto Sobrecostilla."
* **Prompt 5 (Desarrollo - Promoción):** "Implementa la verificación del Combo Parrillero (10% sobre carnes, carbón y sal) mediante banderas booleanas."
* **Prompt 6 (Desarrollo - Unidades Cerradas):** "Aplica `math.ceil` en productos por pack o botella para no dejar asistentes sin ración."
* **Prompt 7 (Final - Presupuesto):** "Implementa una regla activa que degrade el corte de Lomo Vetado a Sobrecostilla y reduzca bebidas y embutidos si supera el presupuesto."
* **Prompt 8 (Final - Menú):** "Construye un menú de opciones `[1] Modo Automático` y `[2] Modo Interactivo` sin pasos redundantes."
* **Prompt 9 (Final - Moneda CLP):** "Redondea montos financieros a pesos chilenos enteros eliminando centavos flotantes."

### A.2 Paradigma Orientado a Objetos (Prompts 10 al 18)
* **Prompt 10 (Inicial - Dominio):** "Modela el Carrito Evento Especial identificando clases `Producto`, `ItemCarrito` y `Carrito` bajo el principio SRP."
* **Prompt 11 (Inicial - Encapsulamiento):** "Encapsula `_stock` como atributo protegido en `Producto` y expón `consumir_stock(cantidad)`."
* **Prompt 12 (Inicial - Entidad Línea):** "Crea `ItemCarrito` asociando producto y cantidad con método `calcular_subtotal()` y `to_dict()`."
* **Prompt 13 (Desarrollo - Strategy):** "Aplica el patrón Strategy con `ReglaDescuento(ABC)` y `@abstractmethod calcular_descuento(carrito)`."
* **Prompt 14 (Desarrollo - Estrategia Concreta):** "Implementa `ReglaComboParrillero` evaluando polimórficamente productos de categoría `carnico`, carbón y sal."
* **Prompt 15 (Desarrollo - Planificador):** "Crea `PlanificadorAsadoPOO` con método factoría `desde_fuentes()`."
* **Prompt 16 (Final - Boleta):** "Estandariza `generar_boleta()` con salida idéntica al imperativo."
* **Prompt 17 (Final - Alineación):** "Alinea el descuento incluyendo embutidos bajo categoría `carnico` en todas las versiones."
* **Prompt 18 (Final - Simulación Aislada):** "Implementa `simular_plan()` reconstruyendo instancias frescas para probar optimizaciones de presupuesto."

### A.3 Paradigma Funcional (Prompts 19 al 27)
* **Prompt 19 (Inicial - Inmutabilidad):** "Diseña el Carrito Evento Especial de forma declarativa pura usando tuplas inmutables sin `.append()`."
* **Prompt 20 (Inicial - Consultas):** "Implementa `obtener_producto_por_id` usando `filter()` y `lambda`."
* **Prompt 21 (Inicial - Constructores):** "Define `crear_item()` como función pura con transparencia referencial."
* **Prompt 22 (Desarrollo - Quiebre Puro):** "Escribe `resolver_carne_con_sustitucion()` retornando una tupla nueva sin mutar el catálogo."
* **Prompt 23 (Desarrollo - Orden Superior):** "Diseña `calcular_descuento_combo_funcional()` usando `any(map(...))`, `filter()` y `functools.reduce()`."
* **Prompt 24 (Desarrollo - Pipeline):** "Construye `calcular_pipeline_evento()` concatenando tuplas inmutables de cada sub-proceso."
* **Prompt 25 (Final - Pureza):** "Elimina cualquier lista mutable o acumulador residual y asegura retorno incondicional en `resolver_insumos()`."
* **Prompt 26 (Final - Paridad):** "Valida exactitud matemática idéntica a `$91.866 CLP` y `$61.884 CLP`."
* **Prompt 27 (Final - Multimodalidad):** "Soporta entrada directa y modo interactivo manteniendo funciones internas puras."

### A.4 Guión de Síntesis para Defensa Oral
*"El sistema demuestra tres paradigmas en Python sobre una misma tienda real de 40 productos: el enfoque Imperativo muta listas y diccionarios secuencialmente; la versión POO protege el stock con encapsulamiento y desacopla promociones mediante el patrón Strategy; y la solución Funcional compone funciones puras sobre tuplas inmutables con `filter`, `map` y `reduce`. La suite automatizada confirma paridad exacta al peso (`$91.866 CLP` base y `$61.884 CLP` optimizado)."*

---

## ANEXO B. CÓDIGO FUENTE COMENTADO Y ENLACE AL REPOSITORIO GITHUB

Para mantener la legibilidad académica del informe sin abultar el documento con más de 1.300 líneas extensas de código repetitivo, el código fuente íntegro, comentado y ejecutable de todo el sistema se encuentra publicado en el repositorio oficial del equipo:

* **Repositorio GitHub Completo:** `https://github.com/frogsillo/proyecto-lenguajes-utem`
  * Versión Imperativa: `src/imperativo/carrito_imperativo.py`
  * Versión POO (Modelos y Strategy): `src/poo/modelos.py`
  * Versión POO (Orquestador): `src/poo/carrito_poo.py`
  * Versión Funcional (Pipeline Puro): `src/funcional/carrito_funcional.py`
  * Tienda Web + API REST: `servidor_tienda.py`
  * Suite de Pruebas Unitarias: `tests/test_equivalencia.py`

A continuación se presentan los **extractos nucleares comentados** de cada paradigma analizados en los Capítulos 2 y 5:

### B.1 Extracto Nuclear Imperativo (`src/imperativo/carrito_imperativo.py`)
```python
# Mutación directa en memoria sobre diccionario compartido y lista acumuladora
if stock_disp < kilos_vac:
    kilos_cub = stock_disp
    kilos_fal = round(kilos_vac - kilos_cub, 2)
    corte_pref["stock"] = 0.0  # Asignación destructiva en el heap
    sub1 = round(kilos_cub * corte_pref["precio"], 2)
    subtotal_gen += sub1       # Acumulación secuencial mutable
    subtotal_combo += sub1
    items.append({"id": corte_pref["id"], "cantidad": kilos_cub, "subtotal": sub1})
```

### B.2 Extracto Nuclear Orientado a Objetos (`src/poo/modelos.py`)
```python
class Producto:
    def consumir_stock(self, cantidad: float) -> float:
        '''Encapsulamiento: protege _stock validando disponibilidad antes de mutar.'''
        if self._stock >= cantidad:
            self._stock = round(self._stock - cantidad, 2)
            return cantidad
        consumido = self._stock
        self._stock = 0.0
        return consumido

class ReglaComboParrillero(ReglaDescuento):
    '''Patrón Strategy y polimorfismo de inclusión sobrescribiendo calcular_descuento.'''
    def calcular_descuento(self, carrito: "Carrito") -> Tuple[float, str]:
        # Evalúa categoría carnico, carbón (prod_06) y sal (prod_07)
        if tiene_carne and tiene_carbon and tiene_sal:
            return float(round(subtotal_afecto * self.porcentaje)), self.nombre
        return 0.0, ""
```

### B.3 Extracto Nuclear Funcional (`src/funcional/carrito_funcional.py`)
```python
def resolver_insumos(catalogo: Tuple[Dict[str, Any], ...], kilos_carne: float, total_personas: int) -> Tuple[Dict[str, Any], ...]:
    '''Concatenación pura de tuplas inmutables (nueva identidad id() sin efectos colaterales).'''
    items: Tuple[Dict[str, Any], ...] = ()
    if kilos_carne > 0:
        prod_carbon = obtener_producto_por_id(catalogo, "prod_06")
        items = items + (crear_item(prod_carbon, math.ceil(kilos_carne / 3.0)),)
    if total_personas > 5:
        prod_sal = obtener_producto_por_id(catalogo, "prod_07")
        items = items + (crear_item(prod_sal, 1),)
    return items

# Reducción declarativa de orden superior con functools.reduce
subtotal_general = round(reduce(lambda acc, it: acc + it["subtotal"], todos_los_items, 0.0), 2)
```

---

## ANEXO C. OUTPUT COMPLETO DE LAS EJECUCIONES DE PRUEBA

### C.1 Salida Verbatim de la Suite de Pruebas Unitarias (`unittest -v`)
```text
test_paridad_cantidad_de_items (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_cantidad_de_items)
Verifica que los tres paradigmas generen exactamente las mismas 8 líneas de compra. ... ok
test_paridad_descuento_promocion (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_descuento_promocion)
Verifica que el descuento por 'Combo Parrillero' sea idéntico en las 3 versiones. ... ok
test_paridad_optimizacion_activa_presupuesto (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_optimizacion_activa_presupuesto)
Verifica que los tres paradigmas apliquen la misma optimización activa ante restricción presupuestaria ($45.000). ... ok
test_paridad_regla_sustitucion_stock (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_regla_sustitucion_stock)
Verifica que los tres paradigmas activen la sustitución de Lomo Vetado por Sobrecostilla. ... ok
test_paridad_subtotal_neto (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_subtotal_neto)
Verifica que el subtotal antes de descuentos sea idéntico en las 3 versiones. ... ok
test_paridad_total_final (tests.test_equivalencia.TestEquivalenciaMultiparadigma.test_paridad_total_final)
Verifica que el total final a pagar sea exactamente idéntico ($91.866 CLP). ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.002s

OK
```

### C.2 Boletas de Venta del Caso Oficial Base (`$91.866 CLP`) y Comparativa Triple
```text
════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: IMPERATIVO
 Evento: Gran Asado Inauguración UTEM
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Lomo Vetado Vacuno                   3.0 kg    $14.990 CLP  $44.970 CLP
   ↳ [STOCK/REGLA]: Stock agotado. Se utilizaron los 3.0 kg disponibles.
Sobrecostilla Vacuno                 1.1 kg     $9.990 CLP  $10.989 CLP
   ↳ [STOCK/REGLA]: Sustituto activado por falta de stock de Lomo Vetado Vacuno.
Chorizo Parrillero Artesanal         3 pack     $4.990 CLP  $14.970 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               4 botella     $2.500 CLP  $10.000 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $99.809 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $7.943 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $91.866 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: ORIENTADO A OBJETOS (POO)
 Evento: Gran Asado Inauguración UTEM
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Lomo Vetado Vacuno                   3.0 kg    $14.990 CLP  $44.970 CLP
   ↳ [STOCK/REGLA]: Stock agotado. Se utilizaron los 3.0 kg disponibles.
Sobrecostilla Vacuno                 1.1 kg     $9.990 CLP  $10.989 CLP
   ↳ [STOCK/REGLA]: Sustituto activado por falta de stock de Lomo Vetado Vacuno.
Chorizo Parrillero Artesanal         3 pack     $4.990 CLP  $14.970 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               4 botella     $2.500 CLP  $10.000 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $99.809 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $7.943 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $91.866 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: FUNCIONAL
 Evento: Gran Asado Inauguración UTEM
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Lomo Vetado Vacuno                   3.0 kg    $14.990 CLP  $44.970 CLP
   ↳ [STOCK/REGLA]: Stock agotado. Se utilizaron los 3.0 kg disponibles.
Sobrecostilla Vacuno                 1.1 kg     $9.990 CLP  $10.989 CLP
   ↳ [STOCK/REGLA]: Sustituto activado por falta de stock de Lomo Vetado Vacuno.
Chorizo Parrillero Artesanal         3 pack     $4.990 CLP  $14.970 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               4 botella     $2.500 CLP  $10.000 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $99.809 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $7.943 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $91.866 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════════════
 CUADRO COMPARATIVO MULTIPARADIGMA — PARIDAD DE RESULTADOS (UTEM)
════════════════════════════════════════════════════════════════════════════════
Métrica / Indicador                 Imperativo             POO       Funcional
────────────────────────────────────────────────────────────────────────────────
Total de Ítems Generados                     8               8               8
Subtotal Neto                      $99.809 CLP     $99.809 CLP     $99.809 CLP
Descuento Combo Parrillero          $7.943 CLP      $7.943 CLP      $7.943 CLP
────────────────────────────────────────────────────────────────────────────────
TOTAL FINAL A PAGAR                $91.866 CLP     $91.866 CLP     $91.866 CLP
════════════════════════════════════════════════════════════════════════════════
  >>> ESTADO: [ÉXITO] Las 3 versiones producen EXACTAMENTE el mismo total. <<<
════════════════════════════════════════════════════════════════════════════════
```

### C.3 Boletas de Venta con Presupuesto Ajustado `$45.000` (`$61.884 CLP`)
```text
════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: IMPERATIVO (OPTIMIZADO $61.884 CLP)
 Evento: Gran Asado UTEM (Presupuesto Ajustado $45.000)
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Sobrecostilla Vacuno                 4.1 kg     $9.990 CLP  $40.959 CLP
Chorizo Parrillero Artesanal         1 pack     $4.990 CLP   $4.990 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               1 botella     $2.500 CLP   $2.500 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $67.329 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $5.445 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $61.884 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: ORIENTADO A OBJETOS (OPTIMIZADO $61.884 CLP)
 Evento: Gran Asado UTEM (Presupuesto Ajustado $45.000)
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Sobrecostilla Vacuno                 4.1 kg     $9.990 CLP  $40.959 CLP
Chorizo Parrillero Artesanal         1 pack     $4.990 CLP   $4.990 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               1 botella     $2.500 CLP   $2.500 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $67.329 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $5.445 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $61.884 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════
 BOLETA DE VENTA OFICIAL — PARADIGMA: FUNCIONAL (OPTIMIZADO $61.884 CLP)
 Evento: Gran Asado UTEM (Presupuesto Ajustado $45.000)
════════════════════════════════════════════════════════════════════════
Producto                              Cant.    P. Unitario     Subtotal
────────────────────────────────────────────────────────────────────────
Sobrecostilla Vacuno                 4.1 kg     $9.990 CLP  $40.959 CLP
Chorizo Parrillero Artesanal         1 pack     $4.990 CLP   $4.990 CLP
   ↳ [STOCK/REGLA]: Calculado para 14 choripanes (packs de 5 u.).
Hamburguesa de Lentejas / G...       2 pack     $3.990 CLP   $7.980 CLP
   ↳ [STOCK/REGLA]: Ración especial para 2 comensal(es) vegetariano(s).
Pimiento Morrón Rojo               2 unidad     $1.200 CLP   $2.400 CLP
Carbón Vegetal Espino 2.5kg         2 bolsa     $3.500 CLP   $7.000 CLP
   ↳ [STOCK/REGLA]: Calculado según 4.1 kg de carne (1 bolsa cada 3 kg).
Sal Parrillera Gruesa 1kg           1 bolsa     $1.500 CLP   $1.500 CLP
   ↳ [STOCK/REGLA]: Requerido para eventos mayores a 5 personas.
Bebida Gaseosa 2.5L               1 botella     $2.500 CLP   $2.500 CLP
   ↳ [STOCK/REGLA]: Calculado para 8.0L totales (0.5L por comensal).
────────────────────────────────────────────────────────────────────────
Subtotal Neto:                                              $67.329 CLP
Descuento (Combo Parrillero (10% en Carne + Carbón + Sal)): - $5.445 CLP
════════════════════════════════════════════════════════════════════════
TOTAL FINAL A PAGAR:                                        $61.884 CLP
════════════════════════════════════════════════════════════════════════


════════════════════════════════════════════════════════════════════════════════
 CUADRO COMPARATIVO MULTIPARADIGMA — PARIDAD DE RESULTADOS (UTEM)
════════════════════════════════════════════════════════════════════════════════
Métrica / Indicador                 Imperativo             POO       Funcional
────────────────────────────────────────────────────────────────────────────────
Total de Ítems Generados                     7               7               7
Subtotal Neto                      $67.329 CLP     $67.329 CLP     $67.329 CLP
Descuento Combo Parrillero          $5.445 CLP      $5.445 CLP      $5.445 CLP
────────────────────────────────────────────────────────────────────────────────
TOTAL FINAL A PAGAR                $61.884 CLP     $61.884 CLP     $61.884 CLP
════════════════════════════════════════════════════════════════════════════════
  >>> ESTADO: [ÉXITO] Las 3 versiones producen EXACTAMENTE el mismo total. <<<
════════════════════════════════════════════════════════════════════════════════
```
