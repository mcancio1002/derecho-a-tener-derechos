import streamlit as st

"""
Homepage similar a "Derecho a tener derechos" (Espacios Abiertos), en Streamlit.

Instalar y ejecutar:
    pip install streamlit
    streamlit run streamlit_app.py

Botones incluidos:
  - Redes sociales (Facebook, Twitter, YouTube, Instagram)
  - Contáctanos y ¡Apóyanos!
  - Menú con submenús (Herramientas, Quiénes somos, Prensa)
  - "Ver más / Ver menos" en cada derecho
  - "Para material educativo pulsa aquí" y "Formato libro B/N" (PDF)
  - Suscríbete (formulario de correo)
  - Volver arriba
"""
import re
from datetime import date

import streamlit as st

st.set_page_config(page_title="Derecho a tener derechos", page_icon="⚖️", layout="wide")

BASE = "https://espaciosabiertos.org"

SOCIALES = [
    ("Facebook", "https://www.facebook.com/espaciosabiertos"),
    ("Twitter", "https://twitter.com/EApuertorico"),
    ("YouTube", "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"),
    ("Instagram", "https://www.instagram.com/espaciosabiertospr/"),
]

# Menú: (texto, enlace, submenú)
MENU = [
    ("Publicaciones", f"{BASE}/publicaciones/", []),
    ("Herramientas", None, [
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
    ("Quiénes somos", None, [
        ("Sobre nosotros", f"{BASE}/sobre-nosotros/"),
        ("Misión", f"{BASE}/sobre-nosotros/#mision"),
    ]),
    ("Blog", f"{BASE}/blog/", []),
    ("Prensa", None, [
        ("EA en los medios", f"{BASE}/ea-en-los-medios/"),
        ("Comunicados de prensa", f"{BASE}/comunicados-de-prensa/"),
        ("Contacto de prensa", f"{BASE}/contacto-de-prensa-2/"),
    ]),
]

DERECHOS = [
    {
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
        "titulo": "2. Derecho a la educación",
        "resumen": "La Constitución de Puerto Rico garantiza una educación que desarrolle plenamente la personalidad.",
        "detalle": "Esto implica un sistema público gratuito y no sectario, que reconozca la diversidad del "
                   "estudiantado y se ofrezca en un ambiente libre de discriminación.",
        "video": "fMN7G4piQV0",
        "pdf": "Educacion-FINAL.pdf",
        "bn": "EA-DERECHOS-02-Educacion-BW.pdf",
    },
    {
        "titulo": "3. Derecho al acceso a la información",
        "resumen": "Toda persona puede conocer la información pública que está en manos del Gobierno.",
        "detalle": "Conocer cómo se manejan los fondos y las decisiones públicas permite opinar, evaluar a los "
                   "funcionarios y participar de forma informada.",
        "video": "1ZD-S44Y36E",
        "pdf": "Informacion-FINAL.pdf",
        "bn": "EA-DERECHOS-03-Informacion-BW.pdf",
    },
    {
        "titulo": "4. Derecho a la participación política",
        "resumen": "Sin participación no hay democracia: todas las personas pueden decidir cómo se gobierna.",
        "detalle": "Participar es más que votar: significa que las propuestas de distintos grupos se "
                   "estudien con seriedad y que cada comunidad tenga voz en las decisiones que la afectan.",
        "video": "KL3BpPgW2FY",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "bn": "EA-DERECHOS-04-PartPolitica-BW.pdf",
    },
    {
        "titulo": "5. Derecho al acceso a la justicia",
        "resumen": "Es el derecho a usar los mecanismos legales para que se protejan todos los demás derechos.",
        "detalle": "No hay acceso a la justicia cuando razones económicas, sociales o culturales hacen que el "
                   "sistema discrimine. Sin él, otros derechos no pueden exigirse.",
        "video": "YurWptHGE5M",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "bn": "EA-DERECHOS-05-Justicia-BW.pdf",
    },
    {
        "titulo": "6. Derecho al trabajo",
        "resumen": "Toda persona puede elegir libremente su trabajo y recibir una paga digna.",
        "detalle": "Los patronos no pueden discriminar y deben garantizar ambientes seguros. También se "
                   "reconoce el derecho a organizarse sindicalmente.",
        "video": "p4gJn6G36VM",
        "pdf": "Trabajo-FINAL.pdf",
        "bn": "EA-DERECHOS-06-Trabajo-BW.pdf",
    },
    {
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

# ---------- Estilos ----------
st.markdown(
    """
    <style>
      .hero { background: linear-gradient(135deg, #1d3b6f, #3b6bb5); color: #fff;
              text-align: center; padding: 56px 24px; border-radius: 12px; margin: 12px 0 24px; }
      .hero h1 { color: #fff; margin: 0 0 12px; }
      .hero p { max-width: 760px; margin: 8px auto; font-size: 18px; }
      .arriba { position: fixed; right: 20px; bottom: 20px; width: 44px; height: 44px; border-radius: 50%;
                background: #e8a317; color: #111 !important; text-decoration: none !important;
                display: flex; align-items: center; justify-content: center; font-size: 20px; z-index: 999; }
      .pie { background: #1d3b6f; color: #fff; padding: 28px; border-radius: 12px; text-align: center; margin-top: 24px; }
      .pie a { color: #fff; margin: 0 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Barra superior: redes + contacto ----------
st.header("", anchor="inicio", divider=False)
barra = st.columns([1, 1, 1, 1, 3, 1.4])
for col, (nombre, url) in zip(barra[:4], SOCIALES):
    col.link_button(nombre, url, use_container_width=True)
barra[5].link_button("Contáctanos", f"{BASE}/contactanos", use_container_width=True)

# ---------- Encabezado: logo, menú, apóyanos ----------
cabecera = st.columns([1.6] + [1] * len(MENU) + [1.2])
cabecera[0].markdown("### Espacios Abiertos")
for col, (texto, url, sub) in zip(cabecera[1:-1], MENU):
    if sub:
        with col.popover(texto, use_container_width=True):
            for t, u in sub:
                st.markdown(f"[{t}]({u})")
    else:
        col.link_button(texto, url, use_container_width=True)
cabecera[-1].link_button("¡Apóyanos!", f"{BASE}/apoyanos/", type="primary", use_container_width=True)

# ---------- Hero ----------
st.markdown(
    """
    <div class="hero">
      <h1>Derechos. Son tuyos. Defiéndelos.</h1>
      <p>Una serie de 7 videos y materiales complementarios para conocer algunos derechos humanos
         universales y derechos constitucionales de Puerto Rico.</p>
      <p>No se puede defender lo que no se conoce.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Los 7 derechos ----------
for i, d in enumerate(DERECHOS):
    clave = f"abierto_{i}"
    st.session_state.setdefault(clave, False)

    texto, video = st.columns(2, gap="large")
    with texto:
        st.subheader(d["titulo"])
        st.write(d["resumen"])
        if st.session_state[clave]:
            st.write(d["detalle"])

        b1, b2, b3 = st.columns([1, 2, 1.4])
        etiqueta = "Ver menos" if st.session_state[clave] else "Ver más"
        if b1.button(etiqueta, key=f"btn_{i}", use_container_width=True):
            st.session_state[clave] = not st.session_state[clave]
            st.rerun()
        b2.link_button("Para material educativo pulsa aquí", f"{BASE}/wp-content/uploads/{d['pdf']}",
                       type="primary", use_container_width=True)
        b3.link_button("Formato libro B/N", f"{BASE}/wp-content/uploads/{d['bn']}",
                       use_container_width=True)
    with video:
        st.video(f"https://www.youtube.com/watch?v={d['video']}")
    st.divider()

# ---------- Suscríbete ----------
st.subheader("Suscríbete")
st.write("Recibe nuestras notificaciones")
with st.form("form_suscribir", clear_on_submit=True):
    correo = st.text_input("Correo electrónico * (requerido)", placeholder="tucorreo@ejemplo.com")
    enviar = st.form_submit_button("Suscribirme", type="primary")
if enviar:
    correo = correo.strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo):
        st.error("Escribe un correo válido.")
    else:
        if correo not in st.session_state.suscritos:
            st.session_state.suscritos.append(correo)
        st.success("¡Gracias por suscribirte!")

# ---------- Pie de página ----------
st.markdown("### ¿Qué es EA?")
st.write(
    "Promovemos la transparencia y la rendición de cuentas en los haberes públicos porque creemos "
    "que una sociedad más abierta será también más justa y equitativa."
)
st.link_button("¡Apóyanos!", f"{BASE}/apoyanos/", type="primary")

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
st.markdown('<a class="arriba" href="#inicio" title="Volver arriba">&uarr;</a>', unsafe_allow_html=True)
