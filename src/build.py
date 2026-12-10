"""Genera index.html (es), en/index.html (en) y las páginas de gracias.

Uso: python3 src/build.py   (desde la raíz del repositorio; necesita node)
El plano sale de src/engine.js; el estado de los lotes de estado.json.
"""
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
TBD = '<span class="tbd">{}</span>'
CORREO = "info@bosquevenado.com"
RAZON = "Tokenizadora, S.A. de C.V."  # razón social del responsable de los datos; ajustar si hay homonimia
MOSTRAR_VOCES = False  # cambiar a True cuando haya testimonios reales con permiso
CUOTA = "$1,000"
DOMICILIO = "Calle 14 esquina #78, oficina 303, colonia México, Mérida, Yucatán"  # cuota anual de mantenimiento por lote
WA = "999 991 0450"

TITULOS = {
    "es": {"detalle": "Plano de la etapa 3. Elige un lote para cotizarlo.",
           "general": "Plano del predio",
           "zona": "Mapa conceptual de la zona",
           "zona_desc": "Bosque Venado, en Seyé, dentro de la reserva estatal del Anillo de Cenotes, a 2 km de Acanceh y 35 km de Mérida por carretera (26 km en línea recta). Hacia Izamal y Maní, pueblos mágicos. Al oriente, los cenotes de Cuzamá y Homún; al sur, la zona arqueológica de Mayapán.",
           "general_desc": "Tablaje de 7 hectáreas rodeado por un anillo de pista y árboles. Al oriente, la etapa 1, Árbol Celta, ya vendida. Al centro, la etapa 2, Bitsapiens Rural: laboratorio de land art y tecnología rural. Al poniente, la etapa 3, de 3 hectáreas, con lotes frente a un circuito de un sentido y una sola entrada."},
    "en": {"detalle": "Phase 3 plan. Choose a lot to get a quote.",
           "general": "Site plan",
           "zona": "Conceptual map of the area",
           "zona_desc": "Bosque Venado, in Seyé, inside the Ring of Cenotes state reserve, 2 km from Acanceh and 35 km from Mérida by road (26 km in a straight line). Toward Izamal and Maní, Pueblos Mágicos. To the east, the cenotes of Cuzamá and Homún; to the south, the Mayapán archaeological site.",
           "general_desc": "A 7-hectare parcel surrounded by a ring of trail and trees. To the east, phase 1, Árbol Celta, already sold. In the middle, phase 2, Bitsapiens Rural: a lab for land art and rural technology. To the west, phase 3, 3 hectares with lots facing a one-way loop street and a single entrance."},
}
GEO = json.loads(subprocess.run(["node", str(ROOT / "src" / "engine.js"), json.dumps(TITULOS)],
                                capture_output=True, text=True, check=True).stdout)
DAT = GEO["datos"]
N_LOTES = len(DAT["lotes"])
N_LOC = DAT["locales"]
COMUN = f'{DAT["comun"] / DAT["G"]["area"] * 100:.0f}%'


def li(items):
    return "".join(f"<li>{a}<small>{b}</small></li>" for a, b in items)


def pasos(items):
    return "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items)


def capas(items):
    return "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in items)


LOGO = ('<svg class="venado" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="miter" stroke-linecap="square" aria-hidden="true">'
        '<rect x="3" y="3" width="94" height="94"/><path d="M30,46 L30,22"/><path d="M70,46 L70,22"/><path d="M22,46 L22,30"/><path d="M78,46 L78,30"/><path d="M38,46 L38,14"/><path d="M62,46 L62,14"/><path d="M22,46 L38,46"/><path d="M78,46 L62,46"/><path d="M40,50 L28,54 L40,58"/><path d="M60,50 L72,54 L60,58"/><path d="M40,46 L60,46 L50,82 Z"/><circle cx="45.6" cy="55" r="1.7" fill="currentColor" stroke="none"/><circle cx="54.4" cy="55" r="1.7" fill="currentColor" stroke="none"/></svg>')


def pilares(items, pend):
    out = []
    for a, b, xs, foto in items:
        lis = "".join(f"<li>{x}</li>" for x in xs)
        out.append(f'<article class="panel"><div class="foto" role="img" aria-label="{foto}"><span class="pend">{pend}: {foto}</span></div>'
                   f'<div class="txt"><h3>{a}</h3><p>{b}</p><ul class="lista">{lis}</ul></div></article>')
    return "".join(out)


def cuatro(items):
    return "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in items)


def reglas(items):
    return "".join(f'<div><h3>{a}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for a, xs in items)


def gente(items, pend):
    out = []
    for nombre, rol, *foto in items:
        alt = re.sub("<[^>]+>", "", nombre)
        img = f'<img src="%IMG%fundadores/{foto[0]}" alt="{alt}" loading="lazy">' if foto else f'<span class="pend">{pend}</span>'
        out.append(f'<div><div class="foto">{img}</div><h3>{nombre}</h3><p>{rol}</p></div>')
    return "".join(out)


def referentes(items):
    return "".join(f'<article><h3>{a}</h3><p class="lugar">{b}</p><p>{c}</p><p><a href="{u}" target="_blank" rel="noopener">{v}</a></p></article>' for a, b, c, u, v in items)


def voces(items, etq):
    return "".join(f'<figure><blockquote><p>{t}</p></blockquote><figcaption><strong>{n}</strong><span>{q}</span><span class="ej">{etq}</span></figcaption></figure>' for t, n, q in items)


def faq(items):
    return "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in items)


ES = dict(
    lang="es-MX", alt_lang="en", alt_label="English", alt_href="en/",
    title="Bosque Venado, Seyé, Yucatán",
    desc=f"Comunidad neorural en Seyé, Yucatán, a 35 km de Mérida, dentro de la reserva estatal del Anillo de Cenotes y cerca de los pueblos mágicos de Izamal y Maní, con agua de pozo, energía solar y sustento propio. {N_LOTES} lotes de 200 m², todos con frente a la calle, con uso vitalicio a través de una serie accionaria tokenizada por La Tokenizadora.",
    draft='Borrador de diseño. Los datos marcados <span class="tbd">así</span> están por definir.',
    home_label="Bosque Venado, inicio", nav_label="Secciones",
    nav_lugar="El lugar", nav_zona="La zona", nav_vida="Agua, energía y sustento", nav_etapa="La etapa 3", nav_cotiza="Cotiza", nav_faq="Preguntas",
    canon="https://bosquevenado.com/", kicker="Preventa de la etapa 3",
    co_etq="La comunidad",
    com_h="Una comunidad intencional, no un fraccionamiento.",
    com_lede="Creemos que la fuerza de una comunidad está en sus lazos: entre sus miembros, y entre la comunidad y Seyé, Acanceh y su gente. Por eso queremos agua limpia, energía propia y un sustento suficiente para compartir e intercambiar. Estamos en preventa: cada participación financia lo común.",
    com_items=cuatro([
        ("Agua, energía y sustento", "Pozo, sol y siembra resueltos en común, con excedentes para intercambiar."),
        ("Lazos con los pueblos", "Queremos crecer junto con Seyé y Acanceh: trabajo local, intercambio y, más adelante, monedas solidarias con nuestros vecinos."),
        ("Confianza entre pares", "Todos nos conocemos. La comunidad aprueba quién entra y quién sale; nadie participa de forma anónima."),
        ("Rigor legal", "Todo está tokenizado y respaldado con acciones de una serie de una SAPI de C.V., con estatutos y reglamento."),
    ]),
    reg_etq="Convivencia", reg_h="Reglamento de convivencia, en esquema.",
    reg_lede="Lo básico para vivir juntos. Empezamos simple; a medida que la comunidad crezca, ella misma escribe y vota la versión final.",
    reglas=reglas([
        ("Admisión y salida", ["Visita y conversación antes de entrar", "La comunidad aprueba a cada nuevo miembro", "Quien hereda o compra pasa por la misma admisión"]),
        ("Decisiones", ["Asamblea periódica de miembros", "Se vota lo que concierne a todos", "Cuando seamos más, la comunidad diseña su propio modelo"]),
        ("Monte y siembra", ["Ningún desmonte sin acuerdo común", "Especies nativas y frutales", "Las zonas de comida y el anillo son de todos"]),
        ("Construcción", ["Hasta 50 m² construidos por lote, el 25% del terreno", "Para construir más, se suma otro lote", "Materiales y alturas según el reglamento", "Se respeta el lindero de cada lote"]),
        ("Agua y energía", ["Cada lote hace su pozo y pone sus paneles", "Uso responsable del agua", "Lo común se mantiene con una cuota"]),
        ("Vida diaria", ["Silencio por la noche", "Mascotas bajo el cuidado de su dueño", "Visitas con aviso a la comunidad"]),
        ("Trabajo común", ["Jornadas en las zonas de comida y el anillo", "Las cosechas comunes se reparten y los excedentes se intercambian", "Cada quien aporta su oficio"]),
        ("Cuotas y conflictos", ["Cuota de " + CUOTA + " al año por lote, desde que se entrega con vialidad", "Lo que sobra va a la reserva común de la sociedad", "Primero se conversa, luego hay mediación", "Si alguien deja de pagar, su participación se subasta entre los vecinos"]),
    ]),
    qs_etq="Quiénes somos", qs_h="Quién impulsa Bosque Venado.",
    qs_lede="Bosque Venado es un proyecto de Alejandro V. Conforme se sumen los primeros colonos, aquí los iremos presentando.",
    gente=gente([
        ("Alejandro V.", "Fundador. Artista y emprendedor.", "alejandro.svg"),
    ], "Foto pendiente"),
    in_etq="Referentes", in_h="Comunidades que nos inspiran.",
    in_lede="Proyectos reales, en México y fuera, que llevan años viviendo así sin ser una religión ni un culto. Los citamos como inspiración; no son testimonios de Bosque Venado.",
    referentes=referentes([
        ("Huehuecoyotl", "Sierra del Tepozteco, Morelos. Desde 1982.",
         "Ecoaldea donde cada familia construyó su casa y entre todos hicieron el camino, la captación de lluvia, un teatro y las tierras de cultivo. La tierra se maneja en común, por acuerdo entre sus miembros.",
         "https://ecovillage.org/resources-library/article/what-is-our-ecovillage/", "Leer su historia"),
        ("Las Cañadas", "Cerca de Huatusco, Veracruz.",
         "Cooperativa agroecológica y centro de permacultura que cuida una de las últimas islas de bosque de niebla del centro de Veracruz, con bosque comestible y formación en agroecología.",
         "https://source.ecoversities.org/Ecoversity:Cooperativa_Agroecologica_Las_Ca%C3%B1adas", "Conocer la cooperativa"),
        ("Sieben Linden", "Sajonia-Anhalt, Alemania. Desde 1997.",
         "Ecoaldea de unos cien adultos. La tierra es de una cooperativa en la que cada miembro compra acciones, y cada quien se mantiene con su propio trabajo, casi siempre dentro de la comunidad.",
         "https://siebenlinden.org/en/economy/", "Ver cómo se organizan"),
        ("Movimiento Transición", "Red mundial de pueblos y barrios.",
         "Comunidades que se organizan para producir comida y energía localmente y fortalecer la economía de su región, sin esperar a que otros lo resuelvan.",
         "https://transitionnetwork.org/es_mx", "Conocer el movimiento"),
    ]),
    vo_etq="Voces", vo_h="Lo que dicen quienes ya están.",
    vo_lede="Testimonios de ejemplo, mientras recopilamos los de quienes viven en las etapas 1 y 2.",
    voces=voces([
        ("Llegamos por el silencio y nos quedamos por la gente. Las jornadas de los sábados en el huerto ya son lo mejor de la semana.", "Mariana", "Etapa 1"),
        ("Compramos dos lotes juntos con mis hermanos. Los niños conocen el monte y nosotros aprendimos a cuidar el agua.", "Tomás", "Dos lotes"),
        ("Me convenció la claridad: sé qué tengo, qué no y cómo se decide. Y el pozo y los paneles ya funcionan.", "Daniela", "Primer lote"),
    ], "Ejemplo"),
    cta_visita="Agenda una visita", cta_clusters="Ver lotes disponibles",
    menu="Menú", cerrar="Cerrar", agenda="Agenda", wa_label="Escríbenos por WhatsApp", wa_corto="WhatsApp", wa_txt_url="Hola%2C%20vi%20bosquevenado.com%20y%20quiero%20saber%20m%C3%A1s%20de%20la%20etapa%203.", nav_visita="Visita",
    hero_tag="Agua, energía y sustento propios, en el monte de Seyé, Yucatán.",
    foto_pend="Foto pendiente", f_hero="Camino de sascab entre palmeras y monte",
    f_ceiba="Una ceiba de tronco claro y raíces anchas en medio del monte", f_ceiba_cap="La ceiba, el árbol sagrado maya, en el monte de Yucatán",
    predio_t="El predio completo",
    predio_p="El tablaje mide 7 hectáreas. Al oriente está la etapa 1, Árbol Celta, con sus 2 hectáreas y las tres construcciones. Al centro, la etapa 2 es Bitsapiens Rural, el proyecto de Alejandro V.: un laboratorio de land art y tecnología rural, con juegos y tareas que se podrán operar a distancia. La etapa 3 ocupa 3 hectáreas al poniente, con frente a la calle pública del sur, y es la que está a la venta. Todo el predio lo rodea un anillo de unos 10 m: una barrera de árboles contra el ruido y el fuego, y una pista de terracería de cerca de un kilómetro para caminar, correr, andar en bici o en cuatrimoto.",
    part_etq="Tu participación", en_etq="Cómo entrar", es_etq="Estructura",
    h1="Agua, energía y sustento propios, en el monte.",
    hero_lede=f"Bosque Venado es una comunidad neorural en Seyé, Yucatán, a 35 km de Mérida, dentro de la reserva estatal del Anillo de Cenotes. En la etapa 3 hay {N_LOTES} lotes de 200 m², todos con frente a la calle. Puedes comprar desde uno, o varios juntos con amigos o familia. Hay una sola entrada con portón, un centro comunitario, zonas de comida en el monte y un anillo para caminar, correr y andar en bici alrededor de las 7 hectáreas.",
    plan_cap="Basado en el levantamiento topográfico del tablaje 3735. La distribución es esquemática y puede ajustarse en el proyecto definitivo.",
    d1_t="Predio", d1="7 hectáreas",
    d2_t="Etapa 3, a la venta", d2="3 hectáreas",
    d3_t="Lotes de 200 m²", d3=f"{N_LOTES}, todos con frente a la calle",
    d4_t="Áreas comunes", d4=f"{COMUN} de la etapa",
    lugar_h="Primero el monte, después todo lo demás.",
    lugar_lede="Ya hay vida en el predio: agua de pozo, energía solar y tres construcciones. Lo común se construye entre todos, con poco impacto y fuera de la red.",
    zona_h="Entre cenotes, pirámides y Mérida.",
    zona_lede="Bosque Venado está en Seyé, Yucatán, a 35 km de Mérida, dentro de la reserva estatal del Anillo de Cenotes y cerca de pueblos mágicos como Izamal y Maní. Queda a 2 km de Acanceh, cuyo nombre en maya significa «lamento del venado». Es monte bajo sobre piedra caliza, sin ríos: el agua corre bajo tierra y aflora en cenotes.",
    zona_items=li([
        ("Agua bajo la piedra", "En Yucatán no hay ríos; el acuífero corre bajo tierra. En el predio, el pozo lo alcanza a 27 metros."),
        ("Dentro del Anillo de Cenotes", "El predio está dentro de la reserva estatal del Anillo de Cenotes, sitio Ramsar trazado por el impacto de Chicxulub. A unos 16 km están los cenotes de Cuzamá y Homún."),
        ("Monte y fauna", "Selva baja que pierde la hoja en secas, sobre laja caliza: ramón, chaká y ceiba, con venado cola blanca."),
        ("Sol y lluvia", "Sol casi todo el año y lluvias de junio a octubre: buen clima para paneles solares y para captar agua."),
        ("Pirámides", "En el centro de Acanceh, la Pirámide de las Máscaras y el Palacio de los Estucos. Mayapán, la última gran capital maya, está a 21 km."),
        ("Gente y cultura", "Pueblos mayas con mercado, milpa, apicultura y haciendas henequeneras, como Yabucú, a 2 km."),
        ("Pueblos mágicos", "Cerca están Izamal, la ciudad amarilla, y Maní, en la Ruta de los Conventos, a unos 45 km en línea recta."),
        ("A 35 km de Mérida", "Unos 35 km por carretera; 26 km en línea recta del centro de Mérida y 27 km del aeropuerto."),
    ]),
    zona_maps="Ver en Google Maps", maps_url="https://www.google.com/maps/search/?api=1&query=Bosque%20Venado%20Sey%C3%A9&query_place_id=ChIJsz1sYwBjVo8Rcw8jvS5bEcg",
    hoy_h="Lo que hay hoy",
    hoy_items=li([
        ("Agua de pozo", "A 27 metros de profundidad"),
        ("Energía solar", "Paneles y baterías en una de las casas habitadas"),
        ("Tres construcciones", "En Árbol Celta, la etapa 1"),
        ("Frente a la calle del sur", "Acceso directo a la etapa 3"),
        ("Cerca de Acanceh", "A unos 1.2 km por la calle 19, según el croquis del plano"),
    ]),
    juntos_h="Lo que construimos juntos", juntos_fecha="Fecha estimada de entrega: febrero de 2027.",
    juntos_items=li([
        ("Una sola entrada", "Avenida de terracería de 20 m con dados para esculturas y portón"),
        ("Circuito de sascab", "De un sentido, con esquinas redondeadas; todos los lotes dan a él"),
        ("Centro comunitario", "Salón con palapa, baños, bodega, paneles, cisterna y punto de residuos"),
        ("Cuatro zonas de comida", "En el monte de las esquinas, con patio de carga y composta"),
        ("Anillo de las 7 hectáreas", "Barrera de árboles y pista para caminar, correr, bici y cuatrimoto"),
        ("Locales junto a la carretera", "Para recuerdos, pizza, café y lo que pida el turismo"),
    ]),
    vida_h="Lo común es lo que te sostiene.",
    vida_lede="Las amenidades de Bosque Venado son el agua, la energía y el sustento que la comunidad produce y cuida en conjunto.",
    pilares=pilares([
        ("Agua", "El agua está a unos 27 metros: el pozo del predio ya la da. Cada lote hace su propio pozo, y el centro comunitario tiene su pozo, su cisterna y captación de lluvia para lo común.",
         ["Pozo propio en cada lote", "Cisterna y captación de lluvia en el centro comunitario", "Agua para las zonas de comida"], "el pozo y el tanque"),
        ("Energía", "Cada casa pone sus propios paneles y baterías, sin depender de la red. El centro comunitario tiene su sistema solar para el salón, los baños y el bombeo.",
         ["Paneles y baterías en cada casa", "Sistema solar del centro comunitario", "Bombeo solar para las zonas de comida"], "los paneles de la casa habitada"),
        ("Sustento", "Empezamos por lo esencial: frutales, milpa y bosque comestible en cuatro zonas del monte, con patios de carga para sacar la cosecha y llevar la composta. Cuando la comunidad o sus miembros tengan excedentes, de cosecha, de oficios o de capital, los usamos para comprar comida a productores y redes locales de Seyé, Acanceh y Yucatán, como el Mercado Renacer del Campo Yucateco. La idea es trabajar mejor, no más, y sostenernos juntos.",
         ["Chaya, plátano, papaya, pitahaya, limón", "Milpa, huerto común y vivero nativo", "Compras a productores de la región", "Intercambio y, más adelante, moneda solidaria, como el Túmin de Veracruz"], "frutales y milpa"),
    ], "Foto pendiente"),
    sin_show="<p>Creemos que la verdadera resiliencia de una comunidad, y mejor aún su antifragilidad, está en los lazos entre sus miembros y entre la comunidad y su contexto local: Seyé, Acanceh y su gente. Esos lazos nos hacen más fuertes que cualquier barda, cerca o arma ante un colapso como el que hoy muchos vaticinan.</p><p>Lo imaginamos a medio camino entre un rancho autosuficiente, una <i>startup society</i> y una ecoaldea de permacultura. No somos un culto ni una religión: cada quien cree y piensa lo que quiere, y lo que nos une es cuidar el agua, la energía, el sustento y a la gente de alrededor.</p><p>Por eso buscamos agua limpia y suficiente, energía fuera de la red y producir buena parte de lo esencial, con excedentes para intercambiar con otros. Más adelante podríamos crear monedas solidarias y proyectos de intercambio con nuestros vecinos, para que esos lazos sigan creciendo.</p>",
    e3_h="La etapa 3, lote por lote.",
    e3_lede=f"Tres hectáreas al poniente del predio, con una sola entrada desde la calle pública: la avenida pasa entre los locales, cruza el anillo y el portón y llega al circuito. El circuito es de un sentido, con esquinas redondeadas, y los {N_LOTES} lotes de 200 m² dan todos a la calle. Toca un lote para cotizarlo o un ícono i para saber qué es cada zona.",
    desliza="Desliza para ver todo el plano.",
    st_disp="Disponible", st_apar="Apartado", st_vend="Vendido",
    z_pub="Calle pública", zoom_t="Acercar o alejar el plano", zoom_mas="Acercar", zoom_menos="Alejar",
    z_sendero="Anillo: pista y barrera de árboles", z_calle="Circuito", z_avenida="Avenida, pista y patios de carga", z_agro="Zona de comida", z_energia="Centro comunitario", z_locales="Locales",
    co_h="Cotiza tu lote.",
    co_lede="Precio de preventa: $500 por m², o $100,000 por lote a 60 meses. Si compras varios lotes, se suman, y mientras más corto el plazo, menor el total. El precio sube 5% cada vez que se venden 10 lotes. Descarga la cotización en PDF o mándanosla por WhatsApp.",
    ficha_vacia="Elige un lote en el plano, o cotiza por número de lotes.",
    co_tam="Número de lotes", co_plazo="Plazo",
    pr_eng="Enganche", pr_total="Precio total", pr_m2="Precio por m²", pr_ahorro="Ahorro contra 60 meses",
    co_pdf="Descargar cotización en PDF", co_pedir="Pedir informes",
    pr_th1="Plazo", pr_th2="Mensualidad", pr_th3="Total", pr_th4="Descuento",
    pr_letra="Enganche de $10,000 por lote en todos los plazos. Si liquidas antes, pagas el precio del plazo en que terminas. El precio de preventa sube 5% cada vez que se venden 10 lotes. La cuota de mantenimiento es anual, de " + CUOTA + " por lote; se cobra desde la entrega del lote, cuando ya tiene vialidad, y se ajusta según lo que necesite la comunidad. Precios en pesos mexicanos, sin intereses. La venta la atiende <a href=\"https://sibarita.casa\" target=\"_blank\" rel=\"noopener\">Casa Sibarita</a>.",
    part_h="Qué te da tu participación, y qué no.",
    part_lede="Tu participación son acciones de una serie de la SAPI de C.V. de La Tokenizadora, representadas por un token. Con ellas recibes el uso vitalicio de uno o varios lotes de 200 m² y voz en cómo se cuida la tierra.",
    si_h="Incluye",
    si_items=li([
        ("Uso vitalicio de tus lotes", "Desde un lote de 200 m² en la etapa 3; puedes sumar lotes contiguos"),
        ("Lo común", "Centro comunitario, zonas de comida, circuito, avenida y anillo, con cuota de mantenimiento"),
        ("Construir en tus lotes", "Tipo, materiales y tamaño según el reglamento de construcción"),
        ("Voto en las decisiones sobre la tierra", "Reglas, mejoras y admisión de nuevos miembros"),
        ("Herencia y reventa", "Tu derecho pasa a tus herederos o a quien compre, con admisión por la comunidad"),
    ]),
    no_h="No incluye",
    no_items=li([
        ("Escritura individual", "La tierra es de la sociedad; tu derecho queda en el registro de acciones"),
        ("Desmonte por tu cuenta", "Cualquier claro se decide en común y con permiso"),
        ("Promesa de rendimiento o plusvalía", "El valor está en el uso y la comunidad"),
    ]),
    part_nota="Los derechos se fijan en los estatutos, el reglamento de uso y tu contrato, que recibes al apartar.",
    en_h="Cómo entrar a la comunidad.",
    en_lede="Antes de pagar, nos conocemos. Una comunidad fuerte empieza por elegir bien a quién se suma.",
    pasos=pasos([
        ("Visita el predio", "Recorre el monte, el pozo y los lotes disponibles."),
        ("Conversa con la comunidad", "Hablamos de valores, expectativas y cómo quieres usar el lugar."),
        ("Aparta tu lote", "Recibes estatutos, reglamento y contrato para revisarlos con calma."),
        ("Firma y registro", "Firmas tu contrato y quedas inscrito en el registro de accionistas."),
        ("Recibe tu token", "La Tokenizadora emite tu token y se asignan tus lotes."),
    ]),
    es_h="La tierra, la sociedad y el token.",
    es_lede="Preferimos poner el dinero en agua, energía y sustento que en trámites, sin perder el rigor: cada participación está respaldada por acciones.",
    capas=capas([
        ("La tierra", "El predio pertenece a una serie accionaria de la SAPI de C.V. de La Tokenizadora, creada para Bosque Venado. Nadie lo puede dividir ni vender por partes."),
        ("Tu participación", "Son acciones de esa serie, inscritas en el registro de accionistas desde que firmas. Eso te da certeza jurídica inmediata, sin escriturar cada lote ni pagar notaría en cada operación."),
        ("El token", "Representa tus acciones y les da fluidez: puedes heredarlas, darlas en garantía o traspasarlas. No es anónimo: cada cambio de titular lo aprueba la comunidad."),
    ]),
    faq_h="Preguntas frecuentes.",
    faq=faq([
        ("¿Qué significa preventa?", "Que lo común se está construyendo con las primeras participaciones. Por eso el precio es más bajo ahora y sube 5% cada vez que se venden 10 lotes."),
        ("¿Por qué no se escritura cada lote?", "Porque la tierra es de la sociedad y tu derecho vive en tus acciones. Así no hay gastos notariales en cada compra, herencia o traspaso, y tienes certeza jurídica desde que quedas inscrito en el registro de accionistas."),
        ("¿Puedo comprar un solo lote?", "Sí, desde un lote de 200 m². Si quieres más espacio, o comprar con amigos o familia, puedes sumar lotes contiguos; cada quien tiene sus acciones."),
        ("¿Todos los lotes tienen entrada en auto?", "Sí. Todos dan al circuito, que es de un sentido y entra y sale por la única avenida, con portón. Para cargas grandes hay patios de carga junto a las zonas de comida."),
        ("¿Puedo construir?", "Sí, hasta 50 m² por lote, que es el 25% del terreno. Si quieres algo más grande, compras otro lote y sumas su superficie. El reglamento de construcción fija materiales y alturas; lo recibes al apartar."),
        ("¿Puedo vender, heredar o dar en garantía mi participación?", "Sí. Tu derecho de uso se transmite con tus acciones, en los términos que fijen los estatutos. Quien las reciba pasa por el mismo proceso de admisión que tú."),
        ("¿Hay agua y luz?", "El agua está a unos 27 metros y cada lote hace su propio pozo. No hay red eléctrica: cada casa pone sus paneles y baterías, y el centro comunitario tiene su propio sistema solar."),
        ("¿Cuánto es la cuota de mantenimiento?", CUOTA + " al año por lote. Se empieza a cobrar desde la entrega del lote, cuando ya tiene vialidad. Cubre el circuito, la avenida, el centro comunitario, el anillo y las zonas de comida, y lo que sobra forma una reserva económica de la sociedad para imprevistos y mejoras. El monto se ajusta según lo que necesite la comunidad."),
        ("¿Qué pasa si dejo de pagar?", "Si dejas de pagar y no te pones al corriente, tu participación se subasta primero entre los vecinos de la comunidad, que ya pasaron por la admisión; si nadie la toma, pasa a La Tokenizadora. Lo que hayas aportado hasta entonces puede perderse a favor de la sociedad, según tu contrato."),
    ]),
    vi_h="Agenda una visita.",
    vi_lede="Cuéntanos quién eres y qué buscas. Te escribimos para coordinar el día y la hora.",
    vi_correo="Correo",
    form_action="/gracias",
    f_honey="No llenes este campo", f_nombre="Nombre", f_email="Correo",
    f_cluster="Lote que te interesa", f_cluster_ph="Opcional, por ejemplo lote 23",
    f_plazo="Plazo que te interesa",
    f_plazo_opts='<option value="">Aún no sé</option><option>60 meses</option><option>48 meses</option><option>36 meses</option><option>24 meses</option><option>12 meses</option><option>Contado</option>',
    f_uso="¿Cómo te imaginas usar el lugar?",
    f_uso_ayuda="Fines de semana, temporadas, vivir ahí, con amigos o familia…",
    f_enviar="Enviar solicitud de visita",
    f_privacidad='Al enviar aceptas el <a href="aviso-de-privacidad.html">aviso de privacidad</a>.',
    ilustrativo="Ubicación de los edificios del centro comunitario, los locales y los dados de las esculturas, ilustrativa.",
    pie_1="<strong>Bosque Venado</strong><br>Tablaje 3735, Seyé, Yucatán.<br>Tokenizado por <a href=\"https://tokenizadora.com\" target=\"_blank\" rel=\"noopener\">La Tokenizadora</a>.<br>Ventas: <a href=\"https://sibarita.casa\" target=\"_blank\" rel=\"noopener\">Casa Sibarita</a>.",
    pie_2="Esta página es informativa y no constituye una oferta pública de valores ni promesa de rendimiento. Las participaciones se ofrecen solo de forma privada, previa visita y admisión. La tierra se posee de forma colectiva bajo los estatutos de la sociedad. <a href=\"aviso-de-privacidad.html\">Aviso de privacidad</a>.",
    JS=dict(
        locale="es-MX", estado_url="estado.json", jspdf="vendor/jspdf-2.5.1.umd.min.js", correo=CORREO,
        meses="{n} meses", contado="Contado", na="N/A", mens_etq="{n} mensualidades", unico="Pago único", al_mes="al mes", incluido="Incluido",
        cluster="Cluster", lote="Lote", lotes="lotes", lotes_t="Lotes", de="de", tam="Tamaño", medidas="Medidas", acceso_t="Acceso",
        acceso={"calle": "Frente al circuito"},
        ver_cl="Cotizar el cluster {c} completo ({n} lotes)",
        stc={"disponible": "Disponible completo", "parcial": "Con lotes disponibles", "apartado": "Apartado", "vendido": "Vendido"}, sup="Superficie", frente="Frente a la calle", fondo="Fondo", ubic="Ubicación", estado="Estado",
        banda={"poniente": "Hilera poniente", "norte": "Hilera norte", "oriente": "Hilera oriente", "sur": "Junto a la avenida", "centro": "Manzana central"},
        contiguos="Cotizas {t} lotes juntos a partir de este; se asignan contiguos.", y_contiguos="y contiguos ({t} lotes)",
        st={"disponible": "Disponible", "apartado": "Apartado", "vendido": "Vendido"},
        cuenta="{d} de {t} lotes disponibles.", quitar="Quitar selección", ficha_vacia="Elige un lote en el plano, o cotiza por número de lotes.",
        t_cap="Todos los plazos para {u} ({m})", total_c="total",
        wa_txt="Hola, me interesa Bosque Venado.",
        co_plazo="Plazo", pr_eng="Enganche", pr_total="Precio total", pr_m2="Precio por m²", pr_ahorro="Ahorro contra 60 meses",
        pr_th1="Plazo", pr_th2="Mensualidad", pr_th3="Total", pr_th4="Descuento", mens_pdf="Mensualidad ({n} pagos)",
        pdf_sub="Cotización de la etapa 3. Tablaje 3735, Seyé, Yucatán.", pdf_folio="Folio", pdf_sin="{u}, por asignar",
        pdf_mapa="Etapa 3", pdf_calle="Calle al sur", pdf_contacto="Contacto", pdf_archivo="Cotizacion-Bosque-Venado",
        pdf_notas="Enganche de $10,000 por lote. Si liquidas antes, pagas el precio del plazo en que terminas. Precios en pesos mexicanos, sin intereses. El precio de preventa sube 5% cada vez que se venden 10 lotes. Esta cotización no aparta el lote: se reserva solo con el apartado firmado. La cuota de mantenimiento es de $1,000 al año por lote y se cobra desde la entrega del lote con vialidad. Ventas: Casa Sibarita, sibarita.casa.",
        pdf_legal="Documento informativo. No constituye una oferta pública de valores ni promesa de rendimiento. Las participaciones son acciones de una serie de la SAPI de C.V. de La Tokenizadora y se ofrecen solo de forma privada, previa visita y admisión.",
        tramo_txt="Preventa, tramo {n}: {p} por m². Quedan {q} {l} a este precio; después sube 5%.", lote1="lote",
        pdf_gen="Generando el PDF…", pdf_ok="Listo. Revisa tus descargas.", pdf_err="No se pudo generar el PDF. Revisa tu conexión e inténtalo de nuevo.",
        vi_correo="Correo",
        info={
            "calle": {"t": "Circuito", "d": "Calle de sascab de 5.5 m, de un sentido, con esquinas redondeadas para que den vuelta pipas y camiones. Todos los lotes dan a ella."},
            "avenida": {"t": "Avenida y portón", "d": "Terracería de 20 m, limpia, con dados de concreto para esculturas en las dos orillas. Es la única entrada: pasa entre los locales, cruza el anillo y el portón, y llega al circuito frente a la plaza de la escultura."},
            "locales": {"t": "Locales", "d": "Locales junto a la carretera, dentro de la barrera de árboles, para atender al turismo: recuerdos, pizza, café. Su estacionamiento se entra por la avenida."},
            "centro": {"t": "Centro comunitario", "d": "Salón con techo de palapa, baños, bodega, paneles solares, cisterna, punto de residuos y estacionamiento de visitas, junto a la entrada."},
            "comida": {"t": "Zona de comida", "d": "Cuatro zonas en el monte de las esquinas para frutales, milpa y bosque comestible. Cada una tiene un patio de carga y composta junto al circuito, para entrar con camioneta."},
            "anillo": {"t": "Anillo", "d": "Rodea las 7 hectáreas: una barrera de árboles contra el ruido y el fuego, y una pista de terracería de 4 m para caminar, correr, andar en bici o en cuatrimoto. La pista sirve también de brecha contra incendios."},
        },
        err_nombre="Escribe tu nombre.", err_email="Escribe un correo válido, por ejemplo nombre@dominio.com."),
)

EN = dict(
    lang="en", alt_lang="es", alt_label="Español", alt_href="../",
    title="Bosque Venado, Seyé, Yucatán",
    desc=f"A neo-rural community in Seyé, Yucatán, 35 km from Mérida, inside the Ring of Cenotes state reserve and near the Pueblos Mágicos of Izamal and Maní, with well water, solar power and its own livelihood. {N_LOTES} lots of 200 m², all facing the street, with lifetime use through a share series tokenized by La Tokenizadora.",
    draft='Design draft. Items marked <span class="tbd">like this</span> are still to be defined.',
    home_label="Bosque Venado, home", nav_label="Sections",
    nav_lugar="The land", nav_zona="The area", nav_vida="Water, power and livelihood", nav_etapa="Phase 3", nav_cotiza="Get a quote", nav_faq="FAQ",
    canon="https://bosquevenado.com/en/", kicker="Phase 3 pre-sale",
    co_etq="The community",
    com_h="An intentional community, not a subdivision.",
    com_lede="We believe a community's strength lies in its ties: among its members, and between the community and Seyé, Acanceh and their people. That is why we want clean water, our own power and a livelihood big enough to share and trade. We are in pre-sale: every stake funds what we share.",
    com_items=cuatro([
        ("Water, power and livelihood", "Well, sun and planting, solved together, with surplus to trade."),
        ("Ties with the towns", "We want to grow together with Seyé and Acanceh: local work, trade and, later on, community currencies with our neighbors."),
        ("Trust among peers", "We all know each other. The community approves who joins and who leaves; no one takes part anonymously."),
        ("Legal rigor", "Everything is tokenized and backed by shares in a series of a SAPI de C.V., with bylaws and rules."),
    ]),
    reg_etq="Living together", reg_h="Community rules, in outline.",
    reg_lede="The basics for living together. We start simple; as the community grows, it writes and votes on the final version itself.",
    reglas=reglas([
        ("Joining and leaving", ["A visit and a conversation before joining", "The community approves every new member", "Heirs and buyers go through the same admission"]),
        ("Decisions", ["Regular members' assembly", "We vote on what concerns everyone", "As we grow, the community designs its own model"]),
        ("Forest and planting", ["No clearing without a shared agreement", "Native species and fruit trees", "The green lanes belong to everyone"]),
        ("Building", ["Up to 50 m² built per lot, 25% of the land", "To build more, add another lot", "Materials and heights set by the rules", "The easement is respected"]),
        ("Water and power", ["Careful use of the well and tank", "Each house can add its own system", "Shared systems are kept up with a fee"]),
        ("Daily life", ["Quiet at night", "Pets in their owners' care", "Visitors announced to the community"]),
        ("Shared work", ["Work days in the garden and lanes", "Shared harvests are divided and surplus is traded", "Everyone brings their own skills"]),
        ("Fees and conflicts", ["MXN " + CUOTA + " a year per lot, from when it is handed over with road access", "What is left goes to the company's shared reserve", "Talk first, then mediation", "If someone stops paying, their stake is auctioned among the neighbors"]),
    ]),
    qs_etq="Who we are", qs_h="The person behind Bosque Venado.",
    qs_lede="Bosque Venado is a project by Alejandro V. As the first settlers join, we will introduce them here.",
    gente=gente([
        ("Alejandro V.", "Founder. Artist and entrepreneur.", "alejandro.svg"),
    ], "Photo pending"),
    in_etq="References", in_h="Communities that inspire us.",
    in_lede="Real projects, in Mexico and abroad, that have lived this way for years without being a religion or a cult. We cite them as inspiration; they are not testimonials from Bosque Venado.",
    referentes=referentes([
        ("Huehuecoyotl", "Sierra del Tepozteco, Morelos. Since 1982.",
         "An ecovillage where each family built its own house and everyone together built the road, rainwater harvesting, a theater and the farmland. The land is managed in common, by agreement among its members.",
         "https://ecovillage.org/resources-library/article/what-is-our-ecovillage/", "Read their story"),
        ("Las Cañadas", "Near Huatusco, Veracruz.",
         "An agroecology cooperative and permaculture center that cares for one of the last islands of cloud forest in central Veracruz, with a food forest and agroecology training.",
         "https://source.ecoversities.org/Ecoversity:Cooperativa_Agroecologica_Las_Ca%C3%B1adas", "Learn about the cooperative"),
        ("Sieben Linden", "Saxony-Anhalt, Germany. Since 1997.",
         "An ecovillage of about a hundred adults. The land belongs to a cooperative in which each member buys shares, and everyone supports themselves with their own work, mostly within the community.",
         "https://siebenlinden.org/en/economy/", "See how they are organized"),
        ("Transition movement", "A worldwide network of towns and neighborhoods.",
         "Communities that organize to produce food and energy locally and strengthen their regional economy, without waiting for someone else to solve it.",
         "https://transitionnetwork.org/", "Learn about the movement"),
    ]),
    vo_etq="Voices", vo_h="What the people already here say.",
    vo_lede="Sample testimonials, while we collect those of the people living in phases 1 and 2.",
    voces=voces([
        ("We came for the quiet and stayed for the people. Saturday work days in the garden are now the best part of the week.", "Mariana", "Phase 1"),
        ("We bought two lots together with my brothers. The kids know the forest and we learned to look after the water.", "Tomás", "Two lots"),
        ("What won me over was the clarity: I know what I have, what I don't and how decisions are made. And the well and panels already work.", "Daniela", "First lot"),
    ], "Sample"),
    cta_visita="Book a visit", cta_clusters="See available lots",
    menu="Menu", cerrar="Close", agenda="Book", wa_label="Message us on WhatsApp", wa_corto="WhatsApp", wa_txt_url="Hi%2C%20I%20saw%20bosquevenado.com%20and%20would%20like%20to%20know%20more%20about%20phase%203.", nav_visita="Visit",
    hero_tag="Your own water, power and livelihood, in the forest of Seyé, Yucatán.",
    foto_pend="Photo pending", f_hero="A sascab road between palms and forest",
    f_ceiba="A pale-trunked ceiba with wide roots in the forest", f_ceiba_cap="The ceiba, the sacred Maya tree, in the Yucatán forest",
    predio_t="The whole parcel",
    predio_p="The parcel covers 7 hectares. On the east side is phase 1, Árbol Celta, with its 2 hectares and the three buildings. In the middle, phase 2 is Bitsapiens Rural, Alejandro V.'s project: a lab for land art and rural technology, with games and tasks that can be operated remotely. Phase 3 takes 3 hectares on the west side, facing the public road to the south, and is the one for sale. A ring about 10 m wide surrounds the whole parcel: a belt of trees against noise and fire, and a dirt trail of almost a kilometer for walking, running, biking or riding an ATV.",
    part_etq="Your stake", en_etq="How to join", es_etq="Structure",
    h1="Your own water, power and livelihood, in the forest.",
    hero_lede=f"Bosque Venado is a neo-rural community in Seyé, Yucatán, 35 km from Mérida, inside the Ring of Cenotes state reserve. Phase 3 has {N_LOTES} lots of 200 m², all facing the street. You can buy a single lot, or several together with friends or family. There is a single gated entrance, a community center, food areas in the forest and a ring for walking, running and biking around the 7 hectares.",
    plan_cap="Based on the topographic survey of parcel 3735. The layout is schematic and may be adjusted in the final project.",
    d1_t="Parcel", d1="7 hectares",
    d2_t="Phase 3, for sale", d2="3 hectares",
    d3_t="Lots of 200 m²", d3=f"{N_LOTES}, all facing the street",
    d4_t="Common areas", d4=f"{COMUN} of the phase",
    lugar_h="The forest first, everything else after.",
    lugar_lede="There is already life on the land: well water, solar power and three buildings. Shared infrastructure is built together, with a light footprint and off the grid.",
    zona_h="Between cenotes, pyramids and Mérida.",
    zona_lede="Bosque Venado is in Seyé, Yucatán, 35 km from Mérida, inside the Ring of Cenotes state reserve and near Pueblos Mágicos such as Izamal and Maní. It is 2 km from Acanceh, whose Maya name means “lament of the deer.” It is low forest on limestone with no rivers: water runs underground and surfaces in cenotes.",
    zona_items=li([
        ("Water under the rock", "Yucatán has no rivers; the aquifer runs underground. On the land, the well reaches it at 27 meters."),
        ("Inside the Ring of Cenotes", "The land lies inside the Ring of Cenotes state reserve, a Ramsar site traced by the Chicxulub impact. The cenotes of Cuzamá and Homún are about 16 km away."),
        ("Forest and wildlife", "Low forest that drops its leaves in the dry season, on limestone: ramón, chaká and ceiba, with white-tailed deer."),
        ("Sun and rain", "Sun most of the year and rain from June to October: good conditions for solar panels and for catching water."),
        ("Pyramids", "In the center of Acanceh, the Pyramid of the Masks and the Stucco Palace. Mayapán, the last great Maya capital, is 21 km away."),
        ("People and culture", "Maya towns with markets, milpa, beekeeping and henequen haciendas, like Yabucú, 2 km away."),
        ("Pueblos Mágicos", "Nearby are Izamal, the yellow city, and Maní, on the Convent Route, about 45 km away in a straight line."),
        ("35 km from Mérida", "About 35 km by road; 26 km in a straight line from downtown Mérida and 27 km from the airport."),
    ]),
    zona_maps="View on Google Maps", maps_url="https://www.google.com/maps/search/?api=1&query=Bosque%20Venado%20Sey%C3%A9&query_place_id=ChIJsz1sYwBjVo8Rcw8jvS5bEcg",
    hoy_h="What is there today",
    hoy_items=li([
        ("Well water", "Reached at 27 meters"),
        ("Solar power", "Panels and batteries in one of the lived-in houses"),
        ("Three buildings", "In Árbol Celta, phase 1"),
        ("Frontage on the south street", "Direct access to phase 3"),
        ("Close to Acanceh", "About 1.2 km along Calle 19, per the survey sketch"),
    ]),
    juntos_h="What we build together", juntos_fecha="Estimated completion: February 2027.",
    juntos_items=li([
        ("A single entrance", "A 20 m dirt avenue with plinths for sculptures and a gate"),
        ("Sascab loop street", "One-way, with rounded corners; every lot faces it"),
        ("Community center", "Hall with a palapa roof, restrooms, storage, panels, cistern and waste point"),
        ("Four food areas", "In the forest corners, with a loading yard and compost"),
        ("Ring around the 7 hectares", "A belt of trees and a trail for walking, running, biking and ATVs"),
        ("Shops by the road", "For souvenirs, pizza, coffee and whatever visitors need"),
    ]),
    vida_h="What we share is what sustains you.",
    vida_lede="The amenities at Bosque Venado are the water, power and livelihood the community produces and looks after together.",
    pilares=pilares([
        ("Water", "Water is about 27 meters down: the existing well already reaches it. Every lot digs its own well, and the community center has its own well, cistern and rainwater catchment for shared needs.",
         ["Each lot's own well", "Cistern and rainwater catchment at the community center", "Water for the food areas"], "the well and the tank"),
        ("Power", "Every house puts up its own panels and batteries, with no grid needed. The community center has its own solar system for the hall, the restrooms and pumping.",
         ["Panels and batteries on every house", "Community center solar system", "Solar pumping for the food areas"], "the panels on the lived-in house"),
        ("Livelihood", "We start with the essentials: fruit trees, milpa and a food forest in four areas of the forest, with loading yards to take the harvest out and bring compost in. When the community or its members have a surplus, of harvest, trades or capital, we use it to buy food from local producers and networks in Seyé, Acanceh and Yucatán, such as the Mercado Renacer del Campo Yucateco. The idea is to work better, not more, and to support each other.",
         ["Chaya, banana, papaya, dragon fruit, lime", "Milpa, shared garden and native nursery", "Buying from producers in the region", "Trade and, later, a community currency, like Veracruz's Túmin"], "fruit trees and milpa"),
    ], "Photo pending"),
    sin_show="<p>We believe the real resilience of a community, and better yet its antifragility, lies in the ties among its members and between the community and its local context: Seyé, Acanceh and their people. Those ties make us stronger than any wall, fence or weapon in the kind of collapse many people predict today.</p><p>We see it somewhere between a self-reliant ranch, a startup society and a permaculture ecovillage. We are not a cult or a religion: everyone believes and thinks what they want, and what brings us together is caring for water, power, livelihood and the people around us.</p><p>That is why we aim for clean and sufficient water, off-grid power and producing much of what is essential, with surplus to trade with others. Later on we could create community currencies and exchange projects with our neighbors, so those ties keep growing.</p>",
    e3_h="Phase 3, lot by lot.",
    e3_lede=f"Three hectares on the west side of the parcel, with a single entrance from the public road: the avenue runs between the shops, crosses the ring and the gate, and reaches the loop street. The loop is one-way, with rounded corners, and all {N_LOTES} lots of 200 m² face the street. Tap a lot to get a quote or an i icon to learn what each area is.",
    desliza="Swipe to see the whole plan.",
    st_disp="Available", st_apar="Reserved", st_vend="Sold",
    z_pub="Public road", zoom_t="Zoom the plan", zoom_mas="Zoom in", zoom_menos="Zoom out",
    z_sendero="Ring: trail and tree belt", z_calle="Loop street", z_avenida="Avenue, trail and loading yards", z_agro="Food area", z_energia="Community center", z_locales="Shops",
    co_h="Get a quote for your lot.",
    co_lede="Pre-sale price: MXN $500 per m², or $100,000 per lot over 60 months. If you buy several lots they add up, and the shorter the term, the lower the total. The price goes up 5% every time 10 lots are sold. Download the quote as a PDF or send it to us on WhatsApp.",
    ficha_vacia="Choose a lot on the plan, or get a quote by number of lots.",
    co_tam="Number of lots", co_plazo="Term",
    pr_eng="Down payment", pr_total="Total price", pr_m2="Price per m²", pr_ahorro="Savings vs. 60 months",
    co_pdf="Download quote as PDF", co_pedir="Ask about it",
    pr_th1="Term", pr_th2="Monthly", pr_th3="Total", pr_th4="Discount",
    pr_letra="MXN $10,000 down payment per lot on every term. If you pay off early, you pay the price of the term in which you finish. The pre-sale price goes up 5% every time 10 lots are sold. The maintenance fee is annual, MXN " + CUOTA + " per lot; it is charged from when the lot is handed over with road access, and adjusted to what the community needs. Prices in Mexican pesos, interest-free. Sales are handled by <a href=\"https://sibarita.casa\" target=\"_blank\" rel=\"noopener\">Casa Sibarita</a>.",
    part_h="What your stake gives you, and what it doesn't.",
    part_lede="Your stake is a set of shares in a series of La Tokenizadora's SAPI de C.V., represented by a token. It gives you lifetime use of one or more 200 m² lots and a say in how the land is cared for.",
    si_h="Included",
    si_items=li([
        ("Lifetime use of your lots", "From a single 200 m² lot in phase 3; you can add adjacent lots"),
        ("Shared areas", "Community center, food areas, loop street, avenue and ring, with a maintenance fee"),
        ("Building on your lots", "Type, materials and size set by the building rules"),
        ("A vote on decisions about the land", "Rules, improvements and admission of new members"),
        ("Inheritance and resale", "Your right passes to your heirs or to a buyer, with admission by the community"),
    ]),
    no_h="Not included",
    no_items=li([
        ("An individual deed", "The land belongs to the company; your right is recorded in the share register"),
        ("Clearing land on your own", "Any clearing is decided together and with permits"),
        ("A promise of returns or appreciation", "The value is in the use and the community"),
    ]),
    part_nota="Your rights are set by the bylaws, the use rules and your contract, which you receive when you reserve.",
    en_h="How to join the community.",
    en_lede="Before any payment, we get to know each other. A strong community starts with choosing well who joins.",
    pasos=pasos([
        ("Visit the land", "Walk the forest, the well and the available lots."),
        ("Talk with the community", "We discuss values, expectations and how you want to use the place."),
        ("Reserve your lot", "You receive the bylaws, rules and contract to review at your own pace."),
        ("Sign and register", "You sign your contract and are entered in the share register."),
        ("Receive your token", "La Tokenizadora issues your token and your lots are assigned."),
    ]),
    es_h="The land, the company and the token.",
    es_lede="We would rather put money into water, power and livelihood than into paperwork, without giving up rigor: every stake is backed by shares.",
    capas=capas([
        ("The land", "The property belongs to a share series of La Tokenizadora's SAPI de C.V., created for Bosque Venado. No one can split it up or sell it in pieces."),
        ("Your stake", "It is a set of shares in that series, entered in the share register as soon as you sign. That gives you legal certainty right away, without a deed for each lot or notary fees on every transaction."),
        ("The token", "It represents your shares and makes them easy to move: you can pass them on, pledge them as collateral or transfer them. It is not anonymous: the community approves every change of holder."),
    ]),
    faq_h="Frequently asked questions.",
    faq=faq([
        ("What does pre-sale mean?", "That the shared infrastructure is being built with the first stakes. That is why the price is lower now and goes up 5% every time 10 lots are sold."),
        ("Why is there no deed for each lot?", "Because the land belongs to the company and your right lives in your shares. That means no notary fees on each purchase, inheritance or transfer, and legal certainty from the moment you are entered in the share register."),
        ("Can I buy a single lot?", "Yes, from one 200 m² lot. If you want more space, or to buy with friends or family, you can add adjacent lots; each person holds their own shares."),
        ("Can every lot be reached by car?", "Yes. Every lot faces the loop street, which is one-way and goes in and out through the single gated avenue. For large loads there are loading yards next to the food areas."),
        ("Can I build?", "Yes, up to 50 m² per lot, which is 25% of the land. If you want something bigger, you buy another lot and add its area. The building rules set materials and heights; you receive them when you reserve."),
        ("Can I sell, pass on or pledge my stake?", "Yes. Your right of use transfers with your shares, on the terms set by the bylaws. The new holder goes through the same admission process you did."),
        ("Is there water and power?", "Water is about 27 meters down and every lot digs its own well. There is no grid connection: every house puts up its own panels and batteries, and the community center has its own solar system."),
        ("How much is the maintenance fee?", "MXN " + CUOTA + " a year per lot. It is charged from when your lot is handed over with road access. It covers the loop street, the avenue, the community center, the ring and the food areas, and whatever is left builds the company's financial reserve for contingencies and improvements. The amount is adjusted to what the community needs."),
        ("What happens if I stop paying?", "If you stop paying and do not catch up, your stake is auctioned first among the neighbors in the community, who have already been through admission; if no one takes it, it passes to La Tokenizadora. What you have paid in up to then may be lost in favor of the company, as set in your contract."),
    ]),
    vi_h="Book a visit.",
    vi_lede="Tell us who you are and what you are looking for. We will write to set a day and time.",
    vi_correo="Email",
    form_action="/en/gracias",
    f_honey="Leave this field empty", f_nombre="Name", f_email="Email",
    f_cluster="Lot you are interested in", f_cluster_ph="Optional, for example lot 23",
    f_plazo="Term you are interested in",
    f_plazo_opts='<option value="">Not sure yet</option><option>60 months</option><option>48 months</option><option>36 months</option><option>24 months</option><option>12 months</option><option>Cash</option>',
    f_uso="How do you picture using the place?",
    f_uso_ayuda="Weekends, seasons, living there, with friends or family…",
    f_enviar="Send visit request",
    f_privacidad='By sending you accept the <a href="privacy.html">privacy notice</a>.',
    ilustrativo="Location of the community center buildings, the shops and the sculpture plinths is illustrative.",
    pie_1="<strong>Bosque Venado</strong><br>Parcel 3735, Seyé, Yucatán, Mexico.<br>Tokenized by <a href=\"https://tokenizadora.com\" target=\"_blank\" rel=\"noopener\">La Tokenizadora</a>.<br>Sales: <a href=\"https://sibarita.casa\" target=\"_blank\" rel=\"noopener\">Casa Sibarita</a>.",
    pie_2="This page is for information only and is not a public offering of securities or a promise of returns. Stakes are offered privately only, after a visit and admission. The land is held collectively under the company's bylaws. <a href=\"privacy.html\">Privacy notice</a>.",
    JS=dict(
        locale="en-US", estado_url="../estado.json", jspdf="../vendor/jspdf-2.5.1.umd.min.js", correo=CORREO,
        meses="{n} months", contado="Cash", na="N/A", mens_etq="{n} monthly payments", unico="Single payment", al_mes="per month", incluido="Included",
        cluster="Cluster", lote="Lot", lotes="lots", lotes_t="Lots", de="of", tam="Size", medidas="Size", acceso_t="Access",
        acceso={"calle": "Facing the loop street"},
        ver_cl="Quote the whole cluster {c} ({n} lots)",
        stc={"disponible": "Fully available", "parcial": "Some lots available", "apartado": "Reserved", "vendido": "Sold"}, sup="Area", frente="Street frontage", fondo="Depth", ubic="Location", estado="Status",
        banda={"poniente": "West row", "norte": "North row", "oriente": "East row", "sur": "By the avenue", "centro": "Central block"},
        contiguos="You are quoting {t} lots together starting from this one; they are assigned side by side.", y_contiguos="and adjacent ({t} lots)",
        st={"disponible": "Available", "apartado": "Reserved", "vendido": "Sold"},
        cuenta="{d} of {t} lots available.", quitar="Clear selection", ficha_vacia="Choose a lot on the plan, or get a quote by number of lots.",
        t_cap="Every term for {u} ({m})", total_c="total",
        wa_txt="Hi, I am interested in Bosque Venado.",
        co_plazo="Term", pr_eng="Down payment", pr_total="Total price", pr_m2="Price per m²", pr_ahorro="Savings vs. 60 months",
        pr_th1="Term", pr_th2="Monthly", pr_th3="Total", pr_th4="Discount", mens_pdf="Monthly payment ({n} payments)",
        pdf_sub="Phase 3 quote. Parcel 3735, Seyé, Yucatán, Mexico.", pdf_folio="Ref.", pdf_sin="{u}, to be assigned",
        pdf_mapa="Phase 3", pdf_calle="South street", pdf_contacto="Contact", pdf_archivo="Bosque-Venado-quote",
        pdf_notas="MXN $10,000 down payment per lot. If you pay off early, you pay the price of the term in which you finish. Prices in Mexican pesos, interest-free. The pre-sale price goes up 5% every time 10 lots are sold. This quote does not reserve the lot: it is reserved only with a signed reservation. The maintenance fee is MXN $1,000 a year per lot, charged from when the lot is handed over with road access. Sales: Casa Sibarita, sibarita.casa.",
        pdf_legal="For information only. Not a public offering of securities or a promise of returns. Stakes are shares in a series of La Tokenizadora's SAPI de C.V. and are offered privately only, after a visit and admission.",
        tramo_txt="Pre-sale, tier {n}: {p} per m². {q} {l} left at this price; then it goes up 5%.", lote1="lot",
        pdf_gen="Generating the PDF…", pdf_ok="Done. Check your downloads.", pdf_err="The PDF could not be generated. Check your connection and try again.",
        vi_correo="Email",
        info={
            "calle": {"t": "Loop street", "d": "A 5.5 m one-way sascab street with rounded corners so water trucks and lorries can turn. Every lot faces it."},
            "avenida": {"t": "Avenue and gate", "d": "A clean 20 m dirt avenue with concrete plinths for sculptures along both edges. It is the only entrance: it runs between the shops, crosses the ring and the gate, and reaches the loop street in front of the sculpture plaza."},
            "locales": {"t": "Shops", "d": "Shops by the road, inside the tree belt, serving visitors: souvenirs, pizza, coffee. Their parking is reached from the avenue."},
            "centro": {"t": "Community center", "d": "A hall with a palapa roof, restrooms, storage, solar panels, a cistern, a waste point and visitor parking, next to the entrance."},
            "comida": {"t": "Food area", "d": "Four areas in the forest corners for fruit trees, milpa and a food forest. Each has a loading yard and compost next to the loop street, so a pickup can drive in."},
            "anillo": {"t": "Ring", "d": "It surrounds the 7 hectares: a belt of trees against noise and fire, and a 4 m dirt trail for walking, running, biking or riding an ATV. The trail also works as a firebreak."},
        },
        err_nombre="Enter your name.", err_email="Enter a valid email, for example name@domain.com."),
)

GRACIAS = {
    "es": ("es-MX", "Solicitud recibida, Bosque Venado", "Recibimos tu solicitud de visita.",
           "Te escribimos en los próximos días para coordinar el día y la hora del recorrido.", "/", "Volver a Bosque Venado"),
    "en": ("en", "Request received, Bosque Venado", "We received your visit request.",
           "We will write in the next few days to set a day and time for the tour.", "/en/", "Back to Bosque Venado"),
}

GR_TPL = """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex, nofollow">
<link href="https://fonts.googleapis.com/css2?family=Alegreya:wght@800&family=Alegreya+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#E8EAE2;color:#18321F;font-family:"Alegreya Sans",system-ui,sans-serif;font-size:1.15rem;line-height:1.6;display:grid;place-items:center;min-height:100vh;padding:24px;box-sizing:border-box}}
main{{max-width:34rem}}h1{{font-family:"Alegreya",Georgia,serif;font-weight:800;font-size:clamp(2.2rem,6vw,3.4rem);line-height:1.05;margin:0 0 .5em}}
a{{display:inline-block;margin-top:1em;background:#18321F;color:#E8EAE2;text-decoration:none;font-weight:700;padding:.8em 1.3em;border-radius:999px}}
a:focus-visible{{outline:3px solid #0F5E66;outline-offset:3px}}</style></head>
<body><main><h1>{h1}</h1><p>{p}</p><a href="{href}">{back}</a></main></body></html>
"""


PRIV = {
    "es": dict(lang="es-MX", archivo="aviso-de-privacidad.html", title="Aviso de privacidad, Bosque Venado", volver="Volver a Bosque Venado", href="./",
        h1="Aviso de privacidad", act="Última actualización: 10 de diciembre de 2026.",
        cuerpo=[
            ("Quién es responsable de tus datos", f"{RAZON}, con domicilio en {DOMICILIO}, es responsable del tratamiento de los datos personales que nos compartes en bosquevenado.com. Puedes escribirnos a <a href=\"mailto:{CORREO}\">{CORREO}</a>."),
            ("Qué datos recabamos", "Solo los que escribes en el formulario de visita: nombre, correo, WhatsApp, el lote que te interesa, el plazo que te interesa y lo que nos cuentes sobre cómo usarías el lugar. No pedimos datos sensibles ni datos de pago."),
            ("Para qué los usamos", "Para contestarte, coordinar tu visita al predio, enviarte cotizaciones y darte seguimiento en el proceso de admisión a la comunidad. No los usamos para publicidad ni los vendemos."),
            ("Con quién los compartimos", "Solo con el equipo de Bosque Venado, La Tokenizadora y Casa Sibarita, que atiende las ventas. El formulario se guarda en Netlify, el servicio que aloja este sitio, que actúa solo como proveedor."),
            ("Tus derechos", f"Puedes pedir en cualquier momento acceder a tus datos, corregirlos, cancelarlos u oponerte a su uso (derechos ARCO), o retirar tu consentimiento. Escríbenos a <a href=\"mailto:{CORREO}\">{CORREO}</a> con tu nombre y lo que necesitas, y te respondemos en un máximo de 20 días hábiles."),
            ("Cambios a este aviso", "Si cambiamos este aviso, publicaremos la nueva versión en esta misma página."),
        ]),
    "en": dict(lang="en", archivo="en/privacy.html", title="Privacy notice, Bosque Venado", volver="Back to Bosque Venado", href="./",
        h1="Privacy notice", act="Last updated: December 10, 2026.",
        cuerpo=[
            ("Who is responsible for your data", f"{RAZON}, located at {DOMICILIO}, Mexico, is responsible for the personal data you share with us at bosquevenado.com. You can write to us at <a href=\"mailto:{CORREO}\">{CORREO}</a>."),
            ("What data we collect", "Only what you enter in the visit form: name, email, WhatsApp, the lot you are interested in, the payment term and what you tell us about how you would use the place. We do not ask for sensitive data or payment details."),
            ("What we use it for", "To reply to you, arrange your visit, send you quotes and follow up during the admission process. We do not use it for advertising and we do not sell it."),
            ("Who we share it with", "Only with the Bosque Venado, La Tokenizadora and Casa Sibarita team, which handles sales. The form is stored by Netlify, the service that hosts this site, acting only as a provider."),
            ("Your rights", f"You can ask at any time to access, correct or delete your data, object to its use, or withdraw your consent. Write to <a href=\"mailto:{CORREO}\">{CORREO}</a> with your name and what you need, and we will reply within 20 business days."),
            ("Changes to this notice", "If we change this notice, we will publish the new version on this page."),
        ]),
}

PRIV_TPL = """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex, nofollow">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#F2EFE9;color:#0E100D;font-family:"Inter Tight","Helvetica Neue",Arial,sans-serif;font-weight:300;font-size:1.05rem;line-height:1.6}}
main{{max-width:720px;margin:0 auto;padding:56px 20px 80px}}a{{color:inherit}}
h1{{font-weight:300;text-transform:uppercase;font-size:clamp(2rem,5vw,3rem);line-height:1;margin:.6em 0 .3em}}
h2{{font-weight:400;text-transform:uppercase;font-size:.85rem;letter-spacing:.03em;margin:2.2em 0 .5em;border-top:1px solid #0E100D;padding-top:14px}}
.act{{color:#5F625B;font-size:.9rem}}.volver{{font-size:.82rem;text-transform:uppercase;letter-spacing:.03em}}
.tbd{{background:rgba(216,178,62,.3);border-bottom:1px dashed #8a6a12;padding:0 .2em}}</style></head>
<body><main><a class="volver" href="{href}">{volver}</a><h1>{h1}</h1><p class="act">{act}</p>{secciones}</main></body></html>
"""


def render(t, key):
    tpl = (ROOT / "src" / "template.html").read_text()
    if not MOSTRAR_VOCES:  # la sección de testimonios se muestra solo con testimonios reales
        tpl = re.sub(r"<!--voces-->.*?<!--/voces-->\n?", "", tpl, flags=re.S)
    data = dict(t)
    data["PLANO_GENERAL"] = GEO[key]["general"]
    data["LOGO"] = LOGO
    data["IMG"] = "img/" if key == "es" else "../img/"
    data["PLANO_DETALLE"] = GEO[key]["detalle"]
    data["PLANO_ZONA"] = GEO[key]["zona"]
    data["JS"] = json.dumps(t["JS"], ensure_ascii=False)
    data["DATOS"] = json.dumps(DAT, separators=(",", ":"))
    estado = json.loads((ROOT / "estado.json").read_text())
    data["ESTADO"] = json.dumps({"lotes": estado.get("lotes", {})})
    data["CORREO_HTML"] = f'<a href="mailto:{CORREO}">{CORREO}</a>' if CORREO else TBD.format("por definir" if key == "es" else "to be defined")
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: str(data[m.group(1)]), tpl).replace("%IMG%", data["IMG"])
    left = re.findall(r"\{\{\w+\}\}", out)
    assert not left, left
    return out


def main():
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(render(ES, "es"))
    (ROOT / "en" / "index.html").write_text(render(EN, "en"))
    for key, d in PRIV.items():
        secc = "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in d["cuerpo"])
        (ROOT / d["archivo"]).write_text(PRIV_TPL.format(secciones=secc, **{k: v for k, v in d.items() if k != "cuerpo"}))
    for key, path in (("es", ROOT / "gracias.html"), ("en", ROOT / "en" / "gracias.html")):
        lang, title, h1, p, href, back = GRACIAS[key]
        path.write_text(GR_TPL.format(lang=lang, title=title, h1=h1, p=p, href=href, back=back))
    print(json.dumps({"lotes": N_LOTES, "locales": N_LOC, "comun": COMUN}, indent=1))


if __name__ == "__main__":
    main()
