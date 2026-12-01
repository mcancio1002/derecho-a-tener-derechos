import streamlit as st

import base64
import html
import re
from datetime import date

import streamlit as st
import streamlit.components.v1 as components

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
    ("🧰 Herramientas", None, [
        ("Derechos", "#derechos"),          # baja a las flashcards de esta misma página
        ("Juegos", "#"),                    # pon aquí el enlace de tus juegos
        ("Material para educadores", "#"),  # pon aquí el enlace del material
    ]),
    ("👋 Quiénes somos", None, [
        ("Sobre nosotros", f"{BASE}/sobre-nosotros/"),
        ("Misión", f"{BASE}/sobre-nosotros/#mision"),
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
      video { border-radius: 24px; border: 5px solid #fff; box-shadow: 0 6px 0 var(--lavanda); }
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

# ---------- Encabezado: logo + botones en una sola fila ----------
# Orden: logo, Herramientas, YouTube, Quiénes somos, Contáctanos
st.header("", anchor="inicio", divider=False)

# Logo incrustado en el código: no hace falta subir ningún archivo de imagen
LOGO_B64 = (
    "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"
)
YOUTUBE = "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"
herramientas, quienes_somos = MENU


def boton_menu(col, texto, sub):
    with col.popover(texto, use_container_width=True):
        for t, u in sub:
            st.markdown(f"[{t}]({u})")


cabecera = st.columns([2.4, 1.2, 1.2, 1.4, 1.3], vertical_alignment="center")
cabecera[0].image(base64.b64decode(LOGO_B64), width=320)
boton_menu(cabecera[1], herramientas[0], herramientas[2])
cabecera[2].link_button("▶️ YouTube", YOUTUBE, use_container_width=True)
boton_menu(cabecera[3], quienes_somos[0], quienes_somos[2])
cabecera[4].link_button("💌 Contáctanos", f"{BASE}/contactanos", use_container_width=True)

st.markdown('<div class="deco">🌈 ⭐ 🎈 ⭐ 🌈</div>', unsafe_allow_html=True)

# ---------- Los 7 derechos: flashcards ----------
COLORES_CARTA = ["#FFD6E8", "#FFF3B0", "#CFF5E7", "#D4ECFF", "#E5DBFF", "#FFE5CC", "#FFD6E8"]
ALTO_CARTA = 600

PLANTILLA_CARTA = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif; color: #4A4063;
         background: transparent; padding: 6px 10px 16px; }
  .escena { perspective: 1200px; max-width: 640px; margin: 0 auto; }
  .carta { height: __ALTO__px; background: __COLOR__; border: 5px solid #fff; border-radius: 32px;
           box-shadow: 0 8px 0 rgba(74,64,99,.25); overflow: hidden; transition: transform .28s ease; }
  .cara { height: 100%; padding: 22px; display: flex; flex-direction: column; align-items: center; }

  /* Frente */
  .frente { justify-content: center; text-align: center; cursor: pointer; gap: 10px;
            border: 4px dashed rgba(74,64,99,.3); border-radius: 26px; margin: 0; }
  .frente .emoji { font-size: 96px; line-height: 1; }
  .frente .num { background: #fff; border-radius: 999px; padding: 4px 18px; font-size: 18px; font-weight: 600; }
  .frente h2 { font-size: 32px; font-weight: 600; line-height: 1.25; }
  .frente .pista { margin-top: 14px; background: #fff; border-radius: 999px; padding: 8px 20px; font-size: 18px; }
  .frente:hover .emoji { transform: scale(1.1) rotate(-4deg); }
  .frente .emoji { transition: transform .15s ease; }

  /* Dorso */
  .dorso { display: none; text-align: center; gap: 12px; overflow-y: auto; justify-content: flex-start; }
  .dorso h3 { font-size: 24px; font-weight: 600; line-height: 1.25; }
  .dorso p { font-size: 18px; line-height: 1.55; }
  .video { width: 100%; aspect-ratio: 16 / 9; flex-shrink: 0; border-radius: 20px; overflow: hidden;
           background: #000; border: 4px solid #fff; }
  .video iframe { width: 100%; height: 100%; border: 0; }
  .detalle { display: none; background: #fff; border-radius: 20px; padding: 12px 16px; text-align: left;
             font-size: 17px; line-height: 1.55; }
  .fila { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; padding-bottom: 6px; }
  .boton { font-family: inherit; font-size: 17px; font-weight: 600; color: #4A4063; background: #D4ECFF;
           border: 3px solid #9CCBFF; border-radius: 999px; padding: 6px 18px; cursor: pointer;
           box-shadow: 0 4px 0 #9CCBFF; }
  .boton:hover { transform: translateY(-2px); }
  .boton.rosa { background: #FFD6E8; border-color: #FF9EC4; box-shadow: 0 4px 0 #FF9EC4; }
</style>

<div class="escena">
  <div class="carta" id="carta">
    <div class="cara frente" id="frente" onclick="voltear()">
      <div class="emoji">__EMOJI__</div>
      <div class="num">Derecho __NUM__ de 7</div>
      <h2>__TITULO__</h2>
      <div class="pista">👆 ¡Toca para voltear!</div>
    </div>
    <div class="cara dorso" id="dorso">
      <h3>__EMOJI__ __TITULO__</h3>
      <div class="video"><iframe id="vid" data-src="https://www.youtube.com/embed/__VIDEO__"
        title="__TITULO__" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen"
        allowfullscreen></iframe></div>
      <p>__RESUMEN__</p>
      <div class="detalle" id="detalle">__DETALLE__</div>
      <div class="fila">
        <button class="boton" id="mas" onclick="mas()">👀 Ver más</button>
        <button class="boton rosa" onclick="voltear()">🔄 Volver</button>
      </div>
    </div>
  </div>
</div>

<script>
  var abierta = false, ocupado = false;
  function voltear() {
    if (ocupado) return;
    ocupado = true;
    var c = document.getElementById('carta');
    c.style.transform = 'rotateY(90deg)';
    setTimeout(function () {
      abierta = !abierta;
      document.getElementById('frente').style.display = abierta ? 'none' : 'flex';
      document.getElementById('dorso').style.display = abierta ? 'flex' : 'none';
      var v = document.getElementById('vid');
      v.src = abierta ? v.dataset.src : 'about:blank';   // al volver, el video se detiene
      c.style.transition = 'none';
      c.style.transform = 'rotateY(-90deg)';
      void c.offsetWidth;
      c.style.transition = 'transform .28s ease';
      c.style.transform = 'rotateY(0deg)';
      setTimeout(function () { ocupado = false; }, 300);
    }, 280);
  }
  function mas() {
    var d = document.getElementById('detalle');
    var visible = d.style.display === 'block';
    d.style.display = visible ? 'none' : 'block';
    document.getElementById('mas').textContent = visible ? '👀 Ver más' : '🙈 Ver menos';
  }
</script>
"""


def flashcard(d, i):
    """Devuelve el HTML de una flashcard (frente: título; dorso: info + video)."""
    valores = {
        "__ALTO__": str(ALTO_CARTA),
        "__COLOR__": COLORES_CARTA[i % len(COLORES_CARTA)],
        "__EMOJI__": d["emoji"],
        "__NUM__": str(i + 1),
        "__TITULO__": html.escape(d["titulo"].split(". ", 1)[-1]),
        "__VIDEO__": d["video"],
        "__RESUMEN__": html.escape(d["resumen"]),
        "__DETALLE__": html.escape(d["detalle"]),
    }
    salida = PLANTILLA_CARTA
    for clave, valor in valores.items():
        salida = salida.replace(clave, valor)
    return salida


st.header("", anchor="derechos", divider=False)

# Las tarjetas van centradas en una columna central
_, centro, _ = st.columns([1, 2.4, 1])
for i, d in enumerate(DERECHOS):
    with centro:
        components.html(flashcard(d, i), height=ALTO_CARTA + 40)
        p1, p2 = st.columns(2)
        p1.link_button("📘 Para material educativo pulsa aquí", f"{BASE}/wp-content/uploads/{d['pdf']}",
                       type="primary", use_container_width=True)
        p2.link_button("🖍️ Formato libro B/N", f"{BASE}/wp-content/uploads/{d['bn']}",
                       use_container_width=True)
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
