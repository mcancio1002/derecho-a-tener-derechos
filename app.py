import streamlit as st

import re
from datetime import date

import streamlit as st

st.set_page_config(page_title="Derecho a tener derechos", page_icon="🌈", layout="wide")

BASE = "https://espaciosabiertos.org"

SOCIALES = [
    ("💙 Facebook", "https://www.facebook.com/espaciosabiertos"),
    ("🐦 Twitter", "https://twitter.com/EApuertorico"),
    ("▶️ YouTube", "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"),
    ("📷 Instagram", "https://www.instagram.com/espaciosabiertospr/"),
]

# Menú: (texto, enlace, submenú)
MENU = [
    ("📰 Publicaciones", f"{BASE}/publicaciones/", []),
    ("🧰 Herramientas", None, [
        ("Crédito por trabajo", f"{BASE}/credito-por-trabajo-para-incentivar-nuestra-economia/"),
        ("Diccionario de la Deuda", f"{BASE}/diccionario-de-la-deuda/"),
        ("Gastos Tributarios", f"{BASE}/privilegios-contributivos/"),
        ("Impuesto Mínimo Global", f"{BASE}/impuesto-minimo-global/"),
        ("Laboratorio Comunitario", "https://laboratoriocomunitario.com/"),
        ("Mapa de impacto EITC", f"{BASE}/mapa-de-impacto-2025/"),
        ("Observatorio Fiscal", "https://www.observatoriofiscalpr.com"),
        ("Quién Me Representa", "https://www.quienmerepresentapr.com/"),
        ("Reclama Tu Dinero", "https://reclamatudineropr.com/"),
        ("Seguridad Alimentaria", f"{BASE}/seguridad-alimentaria/"),
    ]),
    ("👋 Quiénes somos", None, [
        ("Sobre nosotros", f"{BASE}/sobre-nosotros/"),
        ("Misión", f"{BASE}/sobre-nosotros/#mision"),
    ]),
    ("✏️ Blog", f"{BASE}/blog/", []),
    ("📣 Prensa", None, [
        ("EA en los medios", f"{BASE}/ea-en-los-medios/"),
        ("Comunicados de prensa", f"{BASE}/comunicados-de-prensa/"),
        ("Contacto de prensa", f"{BASE}/contacto-de-prensa-2/"),
    ]),
]

DERECHOS = [
    {
        "emoji": "🌍",
        "titulo": "1. El derecho a tener derechos",
        "resumen": "La idea de que toda persona tiene derecho a tener derechos se asocia con Hannah Arendt.",
        "detalle": "Arendt reflexionó sobre la situación de quienes quedan sin ciudadanía y por tanto fuera "
                   "de la protección de la ley. De ahí surge el reconocimiento de que todos los individuos "
                   "pueden reclamar que sus derechos sean respetados.",
        "video": "rMizWVmnEZA",
        "pdf": "Derecho-FINAL.pdf",
        "bn": "EA-DERECHOS-01-Derechos-BW.pdf",
    },
    {
        "emoji": "📚",
        "titulo": "2. Derecho a la educación",
        "resumen": "La Constitución de Puerto Rico garantiza una educación que desarrolle plenamente la personalidad.",
        "detalle": "Esto implica un sistema público gratuito y no sectario, que reconozca la diversidad del "
                   "estudiantado y se ofrezca en un ambiente libre de discriminación.",
        "video": "fMN7G4piQV0",
        "pdf": "Educacion-FINAL.pdf",
        "bn": "EA-DERECHOS-02-Educacion-BW.pdf",
    },
    {
        "emoji": "🔍",
        "titulo": "3. Derecho al acceso a la información",
        "resumen": "Toda persona puede conocer la información pública que está en manos del Gobierno.",
        "detalle": "Conocer cómo se manejan los fondos y las decisiones públicas permite opinar, evaluar a los "
                   "funcionarios y participar de forma informada.",
        "video": "1ZD-S44Y36E",
        "pdf": "Informacion-FINAL.pdf",
        "bn": "EA-DERECHOS-03-Informacion-BW.pdf",
    },
    {
        "emoji": "🗳️",
        "titulo": "4. Derecho a la participación política",
        "resumen": "Sin participación no hay democracia: todas las personas pueden decidir cómo se gobierna.",
        "detalle": "Participar es más que votar: significa que las propuestas de distintos grupos se "
                   "estudien con seriedad y que cada comunidad tenga voz en las decisiones que la afectan.",
        "video": "KL3BpPgW2FY",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "bn": "EA-DERECHOS-04-PartPolitica-BW.pdf",
    },
    {
        "emoji": "⚖️",
        "titulo": "5. Derecho al acceso a la justicia",
        "resumen": "Es el derecho a usar los mecanismos legales para que se protejan todos los demás derechos.",
        "detalle": "No hay acceso a la justicia cuando razones económicas, sociales o culturales hacen que el "
                   "sistema discrimine. Sin él, otros derechos no pueden exigirse.",
        "video": "YurWptHGE5M",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "bn": "EA-DERECHOS-05-Justicia-BW.pdf",
    },
    {
        "emoji": "🛠️",
        "titulo": "6. Derecho al trabajo",
        "resumen": "Toda persona puede elegir libremente su trabajo y recibir una paga digna.",
        "detalle": "Los patronos no pueden discriminar y deben garantizar ambientes seguros. También se "
                   "reconoce el derecho a organizarse sindicalmente.",
        "video": "p4gJn6G36VM",
        "pdf": "Trabajo-FINAL.pdf",
        "bn": "EA-DERECHOS-06-Trabajo-BW.pdf",
    },
    {
        "emoji": "💛",
        "titulo": "7. Derecho a la dignidad",
        "resumen": "La dignidad es el valor que tiene toda persona por el simple hecho de serlo.",
        "detalle": "Respetarla obliga a crear condiciones para satisfacer necesidades básicas y a no "
                   "discriminar por edad, sexo, raza, nacionalidad, orientación u otra condición.",
        "video": "yTGCsf9OpmA",
        "pdf": "Dignidad-FINAL.pdf",
        "bn": "EA-DERECHOS-07-Dignidad-BW.pdf",
    },
]

# ---------- Estado ----------
if "suscritos" not in st.session_state:
    st.session_state.suscritos = []  # En producción, usa una base de datos.

# ---------- Estilos pastel para niños ----------
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&display=swap');

      :root {
        --crema: #FFF9F0;
        --rosa: #FFD6E8;     --rosa-fuerte: #FF9EC4;
        --durazno: #FFE5CC;
        --amarillo: #FFF3B0;
        --menta: #CFF5E7;
        --cielo: #D4ECFF;    --cielo-fuerte: #9CCBFF;
        --lavanda: #E5DBFF;
        --texto: #4A4063;
      }

      /* Fondo con degradado suave */
      .stApp {
        background: linear-gradient(180deg, #FFF9F0 0%, #F3EBFF 45%, #E6F7F1 100%);
        color: var(--texto);
      }
      .stApp p, .stApp label, .stApp a, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
      .stApp input, .stApp button {
        font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif;
        color: var(--texto);
      }
      .stApp p { font-size: 1.15rem; line-height: 1.7; }
      [data-testid="stHeader"] { background: transparent; }

      /* Botones (normales, de enlace y desplegables) */
      button[data-testid^="stBaseButton"], a[data-testid^="stBaseLinkButton"],
      [data-testid="stPopover"] button {
        background: var(--cielo);
        border: 3px solid var(--cielo-fuerte);
        border-radius: 999px;
        padding: 0.4rem 1rem;
        font-weight: 600;
        box-shadow: 0 4px 0 var(--cielo-fuerte);
        transition: transform .12s ease, box-shadow .12s ease;
      }
      button[data-testid^="stBaseButton"] p, a[data-testid^="stBaseLinkButton"] p,
      [data-testid="stPopover"] button p { font-size: 1.05rem; font-weight: 600; }
      button[data-testid^="stBaseButton"]:hover, a[data-testid^="stBaseLinkButton"]:hover,
      [data-testid="stPopover"] button:hover {
        transform: translateY(-3px) rotate(-1deg);
        box-shadow: 0 7px 0 var(--cielo-fuerte);
        border-color: var(--cielo-fuerte);
        color: var(--texto);
      }
      button[data-testid^="stBaseButton"]:active, a[data-testid^="stBaseLinkButton"]:active {
        transform: translateY(2px); box-shadow: 0 1px 0 var(--cielo-fuerte);
      }

      /* Botones principales: rosa */
      button[data-testid="stBaseButton-primary"], a[data-testid="stBaseLinkButton-primary"],
      button[data-testid="stBaseButton-primaryFormSubmit"] {
        background: var(--rosa);
        border-color: var(--rosa-fuerte);
        box-shadow: 0 4px 0 var(--rosa-fuerte);
      }
      button[data-testid="stBaseButton-primary"]:hover, a[data-testid="stBaseLinkButton-primary"]:hover,
      button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
        border-color: var(--rosa-fuerte);
        box-shadow: 0 7px 0 var(--rosa-fuerte);
      }

      /* Títulos de cada derecho: etiquetas de colores pastel */
      .titulo { display: inline-block; margin: 0 0 10px; padding: 8px 22px; border-radius: 999px;
                font-size: 1.55rem; font-weight: 600; border: 3px dashed rgba(74,64,99,.35); }
      .c0 { background: var(--rosa); }     .c1 { background: var(--amarillo); }
      .c2 { background: var(--menta); }    .c3 { background: var(--cielo); }
      .c4 { background: var(--lavanda); }  .c5 { background: var(--durazno); }
      .c6 { background: var(--rosa); }

      /* Caja del texto "Ver más" */
      .detalle { background: #fff; border: 3px solid var(--lavanda); border-radius: 22px;
                 padding: 14px 20px; margin: 8px 0 12px; font-size: 1.1rem; line-height: 1.7;
                 box-shadow: 0 4px 0 var(--lavanda); }

      /* Videos y separadores */
      iframe, video { border-radius: 24px; border: 5px solid #fff; box-shadow: 0 6px 0 var(--lavanda); }
      .deco { text-align: center; font-size: 1.6rem; letter-spacing: 8px; margin: 18px 0; }

      /* Formulario de suscripción */
      [data-testid="stForm"] { background: var(--amarillo); border: 3px dashed #F2C94C;
                               border-radius: 28px; padding: 20px 26px; }
      .stTextInput input { border-radius: 999px; border: 3px solid var(--cielo-fuerte);
                           background: #fff; padding: 10px 18px; font-size: 1.1rem; }

      /* Mensajes de éxito / error */
      [data-testid="stAlert"] { border-radius: 20px; }

      /* Pie de página */
      .pie { background: linear-gradient(135deg, #E5DBFF, #D4ECFF, #CFF5E7); color: var(--texto);
             padding: 28px; border-radius: 32px; text-align: center; margin-top: 24px;
             border: 4px solid #fff; box-shadow: 0 6px 0 var(--lavanda); }
      .pie a { color: var(--texto); font-weight: 600; margin: 0 10px; }

      /* Volver arriba */
      .arriba { position: fixed; right: 20px; bottom: 20px; width: 56px; height: 56px; border-radius: 50%;
                background: var(--amarillo); color: var(--texto) !important; text-decoration: none !important;
                display: flex; align-items: center; justify-content: center; font-size: 26px; z-index: 999;
                border: 4px solid #F2C94C; box-shadow: 0 5px 0 #F2C94C; }
      .arriba:hover { transform: translateY(-4px); }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Barra superior: redes + contacto ----------
st.header("", anchor="inicio", divider=False)
barra = st.columns([1, 1, 1, 1, 2, 1.4])
for col, (nombre, url) in zip(barra[:4], SOCIALES):
    col.link_button(nombre, url, use_container_width=True)
barra[5].link_button("💌 Contáctanos", f"{BASE}/contactanos", use_container_width=True)

# ---------- Encabezado: logo, menú, apóyanos ----------
cabecera = st.columns([1.6] + [1] * len(MENU) + [1.2])
cabecera[0].markdown("### 🌈 Espacios Abiertos")
for col, (texto, url, sub) in zip(cabecera[1:-1], MENU):
    if sub:
        with col.popover(texto, use_container_width=True):
            for t, u in sub:
                st.markdown(f"[{t}]({u})")
    else:
        col.link_button(texto, url, use_container_width=True)
cabecera[-1].link_button("💖 ¡Apóyanos!", f"{BASE}/apoyanos/", type="primary", use_container_width=True)

st.markdown('<div class="deco">🌈 ⭐ 🎈 ⭐ 🌈</div>', unsafe_allow_html=True)

# ---------- Los 7 derechos ----------
for i, d in enumerate(DERECHOS):
    clave = f"abierto_{i}"
    st.session_state.setdefault(clave, False)

    texto, video = st.columns(2, gap="large")
    with texto:
        st.markdown(f'<div class="titulo c{i}">{d["emoji"]} {d["titulo"]}</div>', unsafe_allow_html=True)
        st.write(d["resumen"])
        if st.session_state[clave]:
            st.markdown(f'<div class="detalle">{d["detalle"]}</div>', unsafe_allow_html=True)

        b1, b2, b3 = st.columns([1, 2, 1.4])
        etiqueta = "🙈 Ver menos" if st.session_state[clave] else "👀 Ver más"
        if b1.button(etiqueta, key=f"btn_{i}", use_container_width=True):
            st.session_state[clave] = not st.session_state[clave]
            st.rerun()
        b2.link_button("📘 Para material educativo pulsa aquí", f"{BASE}/wp-content/uploads/{d['pdf']}",
                       type="primary", use_container_width=True)
        b3.link_button("🖍️ Formato libro B/N", f"{BASE}/wp-content/uploads/{d['bn']}",
                       use_container_width=True)
    with video:
        st.video(f"https://www.youtube.com/watch?v={d['video']}")
    st.markdown('<div class="deco">⭐ 🎈 ⭐</div>', unsafe_allow_html=True)

# ---------- Suscríbete ----------
st.markdown('<div class="titulo c1">💌 Suscríbete</div>', unsafe_allow_html=True)
st.write("Recibe nuestras notificaciones")
with st.form("form_suscribir", clear_on_submit=True):
    correo = st.text_input("Correo electrónico * (requerido)", placeholder="tucorreo@ejemplo.com")
    enviar = st.form_submit_button("🚀 Suscribirme", type="primary")
if enviar:
    correo = correo.strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo):
        st.error("Escribe un correo válido.")
    else:
        if correo not in st.session_state.suscritos:
            st.session_state.suscritos.append(correo)
        st.success("¡Gracias por suscribirte! 🎉")

# ---------- Pie de página ----------
st.markdown('<div class="deco">🌈 ⭐ 🎈 ⭐ 🌈</div>', unsafe_allow_html=True)
st.markdown('<div class="titulo c2">🌱 ¿Qué es EA?</div>', unsafe_allow_html=True)
st.write(
    "Promovemos la transparencia y la rendición de cuentas en los haberes públicos porque creemos "
    "que una sociedad más abierta será también más justa y equitativa."
)
st.link_button("💖 ¡Apóyanos!", f"{BASE}/apoyanos/", type="primary")

redes = " ".join(f'<a href="{u}" target="_blank">{n}</a>' for n, u in SOCIALES)
st.markdown(
    f"""
    <div class="pie">
      <p>Síguenos en: {redes}</p>
      <p>
        <a href="{BASE}/contactanos-2/" target="_blank">Contáctanos</a>
        <a href="{BASE}/sitemap/" target="_blank">Sitemap</a>
        <a href="{BASE}/politica-de-privacidad/" target="_blank">Política de privacidad</a>
      </p>
      <p>&copy; {date.today().year} Espacios Abiertos.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Volver arriba ----------
st.markdown('<a class="arriba" href="#inicio" title="Volver arriba">🚀</a>', unsafe_allow_html=True)

# ---------- Volver arriba ----------
st.markdown('<a class="arriba" href="#inicio" title="Volver arriba">&uarr;</a>', unsafe_allow_html=True)
