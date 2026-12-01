import streamlit as st

import base64
import html
import json

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Derecho a tener derechos", page_icon="🎓", layout="wide")

BASE = "https://espaciosabiertos.org"

SOCIALES = [
    ("💙 Facebook", "https://www.facebook.com/espaciosabiertos"),
    ("🐦 Twitter", "https://twitter.com/EApuertorico"),
    ("▶️ YouTube", "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"),
    ("📷 Instagram", "https://www.instagram.com/espaciosabiertospr/"),
]

# Menú: (texto, enlace, submenú)
YOUTUBE = "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"

QUIENES_SOMOS = [
    ("Sobre nosotros", f"{BASE}/sobre-nosotros/"),
    ("Misión", f"{BASE}/sobre-nosotros/#mision"),
]

DERECHOS = [
    {
        "emoji": "🌍",
        "titulo": "1. El derecho a tener derechos",
        "resumen": "La filósofa alemana Hannah Arendt fue una de las personas que explicó por qué todos tenemos derecho a tener derechos.",
        "detalle": [
            "En 1933, cuando un grupo llamado los nazis gobernaba Alemania, muchas personas judías perdieron su ciudadanía. Hannah Arendt fue una de ellas. Al perder su ciudadanía, también perdió la protección de las leyes de su país. A las personas que no tienen la ciudadanía de ningún país se les llama apátridas.",
            "Hannah Arendt estudió las dificultades que enfrentan las personas que no tienen un país que las proteja. Ella defendía que todas las personas deben tener derechos, sin importar quiénes sean o dónde vivan.",
            "Hoy reconocemos que todas las personas tienen derechos humanos y que estos deben respetarse y protegerse. El derecho a tener derechos significa que nadie debe quedarse sin protección y que todas las personas pueden exigir que se respeten sus derechos.",
        ],
        "video": "rMizWVmnEZA",
        "pdf": "Derecho-FINAL.pdf",
        "bn": "EA-DERECHOS-01-Derechos-BW.pdf",
    },
    {
        "emoji": "📚",
        "titulo": "2. Derecho a la educación",
        "resumen": "La Constitución de Puerto Rico establece que todas las personas tienen derecho a recibir una educación que les ayude a aprender, crecer y respetar los derechos y las libertades de los demás.",
        "detalle": [
            "También establece que debe existir un sistema de escuelas públicas gratuito y que no favorezca ninguna religión. La educación debe ser gratuita en las escuelas primarias y secundarias. Además, la escuela primaria debe ser obligatoria, siempre que el Gobierno tenga los recursos necesarios.",
            "El derecho a la educación no significa solamente poder ir a la escuela. También significa recibir una buena educación que ayude a desarrollar nuestras habilidades y talentos. Las escuelas deben respetar las diferencias de cada estudiante, atender sus necesidades y ofrecer un ambiente donde todos sean tratados con igualdad y respeto.",
        ],
        "video": "fMN7G4piQV0",
        "pdf": "Educacion-FINAL.pdf",
        "bn": "EA-DERECHOS-02-Educacion-BW.pdf",
    },
    {
        "emoji": "🔍",
        "titulo": "3. Derecho al acceso a la información",
        "resumen": "La información es muy importante para nuestra democracia. Todas las personas tienen derecho a conocer la información pública que tiene el Gobierno.",
        "detalle": [
            "Cuando conocemos lo que sucede en nuestro país y comunidad, podemos compartir nuestras ideas, dar opiniones y ayudar a tomar decisiones. Tener acceso a la información nos permite expresarnos, aprender y tomar mejores decisiones.",
            "El Gobierno tiene la responsabilidad de trabajar con transparencia, es decir, de permitir que las personas conozcan cómo realiza su trabajo. Tenemos derecho a saber cómo utiliza el dinero público, qué decisiones toma y cómo trabajan sus funcionarios.",
            "Para conocer esta información, podemos consultar documentos, estadísticas y otros datos que nos ayuden a entender lo que sucede en Puerto Rico y cómo trabaja el Gobierno.",
        ],
        "video": "1ZD-S44Y36E",
        "pdf": "Informacion-FINAL.pdf",
        "bn": "EA-DERECHOS-03-Informacion-BW.pdf",
    },
    {
        "emoji": "🗳️",
        "titulo": "4. Derecho a la participación política",
        "resumen": "La participación de las personas es necesaria para que exista una democracia. Todas las personas tienen derecho a participar y ayudar a tomar decisiones sobre cómo se gobierna nuestro país. Este derecho es igual para todos, sin importar sus diferencias.",
        "detalle": [
            "Participar significa que las opiniones, ideas y experiencias de las personas deben ser escuchadas y tomadas en cuenta. No es suficiente con escuchar lo que alguien tiene que decir; también es importante estudiar sus ideas y propuestas con atención.",
            "La participación política no significa solamente votar en las elecciones o pertenecer a un partido político. También significa compartir ideas, trabajar en equipo y proponer soluciones para mejorar nuestra escuela, comunidad y país. Todas las personas podemos ayudar a resolver los problemas que nos afectan.",
        ],
        "video": "KL3BpPgW2FY",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "bn": "EA-DERECHOS-04-PartPolitica-BW.pdf",
    },
    {
        "emoji": "⚖️",
        "titulo": "5. Derecho al acceso a la justicia",
        "resumen": "Todas las personas tienen derecho a recibir un trato justo y a buscar ayuda cuando sus derechos no son respetados. El acceso a la justicia permite que las personas acudan a los tribunales y otras instituciones para proteger sus derechos.",
        "detalle": [
            "No existe justicia cuando una persona recibe un trato diferente o injusto por su situación económica, social, sus ideas o su cultura.",
            "El acceso a la justicia ayuda a proteger otros derechos, como el derecho al trabajo, a la educación y a recibir información. Todas las personas deben tener la misma oportunidad de pedir ayuda y recibir protección cuando lo necesiten.",
        ],
        "video": "YurWptHGE5M",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "bn": "EA-DERECHOS-05-Justicia-BW.pdf",
    },
    {
        "emoji": "🛠️",
        "titulo": "6. Derecho al trabajo",
        "resumen": "Todas las personas tienen derecho a escoger libremente el trabajo que desean realizar. Nadie debe tener menos oportunidades de conseguir un empleo por su edad, género o situación social.",
        "detalle": [
            "Los patronos, ya sean empresas o el Gobierno, no pueden tratar injustamente a las personas por su edad, color de piel, sexo, lugar de nacimiento, creencias, ideas o por otras diferencias personales.",
            "Toda persona que trabaja tiene derecho a recibir un pago justo por su esfuerzo. También tiene derecho a unirse con otros trabajadores para defender sus derechos y pedir mejores condiciones de trabajo.",
            "Los patronos deben ofrecer lugares de trabajo seguros, adecuados y libres de discriminación. Gracias al esfuerzo de muchos trabajadores que se han unido para defender sus derechos, hoy existen mejores reglas y condiciones de trabajo.",
        ],
        "video": "p4gJn6G36VM",
        "pdf": "Trabajo-FINAL.pdf",
        "bn": "EA-DERECHOS-06-Trabajo-BW.pdf",
    },
    {
        "emoji": "💛",
        "titulo": "7. Derecho a la dignidad",
        "resumen": "La dignidad humana significa que todas las personas tienen un gran valor por el simple hecho de existir. Respetar la dignidad significa tratar a todos con igualdad, ayudarles a cubrir sus necesidades básicas y permitirles crecer y desarrollarse.",
        "detalle": [
            "Respetar la dignidad es muy importante para vivir en una sociedad donde todas las personas sean tratadas con justicia y respeto, tanto por los demás como por el Gobierno.",
            "La dignidad humana celebra las diferencias.",
            "Nadie debe ser tratado injustamente por su edad, color de piel, apariencia, lugar de nacimiento, situación económica, género o por ser diferente a los demás.",
            "El Gobierno tiene la responsabilidad de proteger la dignidad de todas las personas. También debe ayudar a que puedan vivir con libertad y tener acceso a servicios importantes, como la salud, la educación y una vivienda segura.",
        ],
        "video": "yTGCsf9OpmA",
        "pdf": "Dignidad-FINAL.pdf",
        "bn": "EA-DERECHOS-07-Dignidad-BW.pdf",
    },
]

# ---------- Estilos pastel para niños ----------
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&family=Open+Sans:wght@600;700;800&display=swap');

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
      /* Información: Verdana. Títulos: Open Sans. Botones: Fredoka. */
      .stApp p, .stApp label, .stApp a, .stApp input {
        font-family: Verdana, Geneva, 'DejaVu Sans', sans-serif;
        color: var(--texto);
      }
      .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
        font-family: 'Open Sans', Arial, Helvetica, sans-serif;
        color: var(--texto);
      }
      .stApp button,
      button[data-testid^="stBaseButton"] p, a[data-testid^="stBaseLinkButton"] p,
      [data-testid="stPopover"] button p, a[data-testid="stPageLink-NavLink"] p,
      div[class*="st-key-juego_"] a p, .st-key-volver a p {
        font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif;
        color: var(--texto);
      }
      .stApp p { font-size: 1.05rem; line-height: 1.7; }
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

      /* Banner con borde colorido */
      .banner { max-width: 1100px; margin: 10px auto 56px; padding: 9px; border-radius: 36px;
                background: linear-gradient(135deg, #FF9EC4, #FFE066, #7ED9B8, #9CCBFF, #C3A6FF, #FF9EC4);
                box-shadow: 0 6px 0 rgba(74,64,99,.25); }
      .banner img { display: block; width: 100%; height: auto; border-radius: 27px; }

      /* Texto de introducción */
      .intro { max-width: 900px; margin: 0 auto 1.6rem; text-align: center; }
      .intro-titulo { font-family: 'Open Sans', Arial, Helvetica, sans-serif;
                      font-size: clamp(1.9rem, 4.2vw, 2.9rem); font-weight: 700; line-height: 1.2;
                      color: var(--texto); margin: 0 0 16px; }
      .intro p { font-size: 1.1rem; line-height: 1.8; margin: 0 0 14px; }
      .intro p:last-child { margin-bottom: 0; }

      /* Pie de página */
      .pie { background: linear-gradient(135deg, #E5DBFF, #D4ECFF, #CFF5E7); color: var(--texto);
             padding: 28px; border-radius: 32px; text-align: center; margin-top: 24px;
             border: 4px solid #fff; box-shadow: 0 6px 0 var(--lavanda); }
      .pie p { margin: 0; }
      .pie a { color: var(--texto); font-weight: 600; margin: 0 10px; }

      /* Página de juegos */
      .juegos-banner { max-width: 1000px; margin: 10px auto 30px; padding: 26px 20px; border-radius: 36px;
                       text-align: center; border: 6px solid #fff; box-shadow: 0 8px 0 rgba(74,64,99,.25);
                       background: linear-gradient(135deg, #FFD6E8, #FFF3B0, #CFF5E7, #D4ECFF, #E5DBFF); }
      .juegos-titulo { font-family: 'Open Sans', Arial, Helvetica, sans-serif;
                       font-size: clamp(2.1rem, 5.5vw, 3.6rem); font-weight: 800; color: var(--texto); margin: 4px 0 8px; }
      .juegos-banner p { font-size: 1.05rem; margin: 0; }
      .flota { display: inline-block; font-size: 2.4rem; margin: 0 10px; animation: flota 2.2s ease-in-out infinite; }
      .flota:nth-child(2) { animation-delay: .3s; } .flota:nth-child(3) { animation-delay: .6s; }
      .flota:nth-child(4) { animation-delay: .9s; } .flota:nth-child(5) { animation-delay: 1.2s; }
      @keyframes flota { 0%, 100% { transform: translateY(0) rotate(-6deg); }
                         50% { transform: translateY(-14px) rotate(6deg); } }
      .como { max-width: 640px; margin: 4px auto 10px; background: #fff; border: 3px dashed var(--cielo-fuerte);
              border-radius: 22px; padding: 10px 18px; text-align: center; font-size: 1rem; }
      /* Botones del menú de juegos */
      div[class*="st-key-juego_"], div[class*="st-key-juego_"] > div,
      div[class*="st-key-juego_"] [data-testid="stElementContainer"],
      div[class*="st-key-juego_"] [data-testid="stPageLink"] { width: 100% !important; max-width: 100% !important; }
      div[class*="st-key-juego_"] a { display: flex; justify-content: center; align-items: center;
          width: 100% !important; height: 170px !important; min-height: 170px !important;
          box-sizing: border-box; padding: 0 14px; border: 5px solid #fff; border-radius: 34px; text-decoration: none;
          box-shadow: 0 9px 0 rgba(74,64,99,.25); transition: transform .15s ease, box-shadow .15s ease; }
      div[class*="st-key-juego_"] a p { font-size: clamp(1.4rem, 2.4vw, 2rem) !important; font-weight: 600;
          line-height: 1.25; text-align: center; margin: 0; }
      div[class*="st-key-juego_"] a:hover { transform: translateY(-7px) rotate(-1.5deg) scale(1.02);
          box-shadow: 0 16px 0 rgba(74,64,99,.25); }
      .st-key-juego_0 a { background: #FFD6E8; } .st-key-juego_1 a { background: #FFF3B0; }
      .st-key-juego_2 a { background: #CFF5E7; } .st-key-juego_3 a { background: #D4ECFF; }

      /* Botón para volver al menú de juegos */
      .st-key-volver a { display: inline-flex; background: var(--amarillo); border: 3px solid #F2C94C;
          border-radius: 999px; padding: 6px 20px; box-shadow: 0 4px 0 #F2C94C; text-decoration: none; }
      .st-key-volver a:hover { transform: translateY(-2px); }

      /* Material para educadores */
      .mat-titulo { font-family: 'Open Sans', Arial, Helvetica, sans-serif; font-size: 1.3rem;
                    font-weight: 700; color: var(--texto); border: 4px solid #fff; border-radius: 22px;
                    padding: 8px 18px; margin: 22px 0 10px; box-shadow: 0 5px 0 rgba(74,64,99,.30); }

      /* Botones desplegables de arriba (Herramientas, Quiénes somos): siempre con el mismo color, también abiertos */
      [data-testid="stPopover"] button, [data-testid="stPopover"] button:hover,
      [data-testid="stPopover"] button:focus, [data-testid="stPopover"] button[aria-expanded="true"] {
        background: var(--cielo) !important; border-color: var(--cielo-fuerte) !important; color: var(--texto) !important;
      }

      /* Menú que se abre: fondo claro y bordes como los botones de arriba */
      div[data-baseweb="popover"], div[data-baseweb="popover"] > div {
        background: transparent !important; border: none !important; box-shadow: none !important;
      }
      div[data-baseweb="popover"] [data-testid="stPopoverBody"], [data-testid="stPopoverBody"] {
        background: var(--crema) !important; border: 3px solid var(--cielo-fuerte) !important;
        border-radius: 24px !important; box-shadow: 0 6px 0 var(--cielo-fuerte) !important;
        padding: 10px 12px !important; min-width: 270px;
      }
      [data-testid="stPopoverBody"] a {
        display: flex !important; align-items: center; gap: .5rem; width: 100%; box-sizing: border-box;
        margin: 6px 0; padding: .4rem 1rem; text-decoration: none !important; opacity: 1 !important;
        background: var(--cielo) !important; border: 3px solid var(--cielo-fuerte) !important;
        border-radius: 999px; box-shadow: 0 4px 0 var(--cielo-fuerte);
        font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif; font-weight: 600;
        transition: transform .12s ease, box-shadow .12s ease;
      }
      [data-testid="stPopoverBody"] a p {
        margin: 0 !important; font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif;
        font-size: 1.05rem; font-weight: 600; color: var(--texto) !important; opacity: 1 !important;
      }
      [data-testid="stPopoverBody"] a, [data-testid="stPopoverBody"] a span { color: var(--texto) !important; }
      [data-testid="stPopoverBody"] a:hover {
        background: var(--amarillo) !important; transform: translateY(-2px); box-shadow: 0 6px 0 var(--cielo-fuerte);
      }
      [data-testid="stPopoverBody"] [data-testid="stMarkdownContainer"] p { margin: 0; }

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

# ---------- Imágenes incrustadas ----------
# Logo incrustado en el código: no hace falta subir ningún archivo de imagen
LOGO_B64 = (
    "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"
)
# Banner incrustado en el código: no hace falta subir ningún archivo de imagen
BANNER_B64 = (
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAUDBAQEAwUEBAQFBQUGBwwIBwcHBw8LCwkMEQ8SEhEPERETFhwXExQaFRERGCEYGh0d"
    "Hx8fExciJCIeJBweHx7/2wBDAQUFBQcGBw4ICA4eFBEUHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4e"
    "Hh4eHh4eHh7/wAARCAGRBEwDAREAAhEBAxEB/8QAHQABAAEFAQEBAAAAAAAAAAAAAAcDBAUGCAECCf/EAFcQAAICAQMCAwUEBQYK"
    "BwYDCQABAgMEBQYREiEHMUEIE1FhcRQiMoFCUpGhsRUjM2JycxY1N0N1gpKitMEkNDY4srPRF1RjdpPhJZTSCRgmU2R0g5bw/8QA"
    "GwEBAAIDAQEAAAAAAAAAAAAAAAEFAgMEBgf/xAA9EQEAAgECAwQHBgYCAQQDAAAAAQIDBBEFITESQVFxBhMiMmGBkTOhscHR4RQj"
    "NEJS8DVyFRZDYoIkU/H/2gAMAwEAAhEDEQA/AOMgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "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"
    "cJwUOiOmyjGUV5fornyMuxM9zmvr9PXlOSPqpf4H+KO2saxT2nr+Ljyl1WKzTHZBv4tOLQ7FvBNNdgtyrePrDUcayjH1KyWqYE8i"
    "P3lZTGbplFv1XC7NfBrj5GLoiYnm8ycbHytSjRoteXfG1pVV2wTtcn+j93tL5Ncc/BBPfyWVkJVzcJpxknw01w0wh8gAAAABe6Rp"
    "8tQyXX9pxsauEXOy7Is6IQivX4t9/KKbfogRCo7MbT9WdmI6s+iqb6JZFHEbO3m4c+XPo39fgEry3F3HuKddtem5OUoR6a1j4fTC"
    "MeeeEoRSS7mFsla9ZdGPSajNzpSZ8oldZO197zp6cjR9anX2+7Kucl2+Rj6/H/lDfPCtbEc8VvpKzhm7g0XGlgW/aceiTfOPk0cw"
    "5fn92a45+aM4tFukuTJiyYp2vEx5rbSY6TZZZVqk8uiM0lXdRFT92+fOUHw5L6NNfPyMmuPitMuqFeTZXVfC+EZNRtgmozXo0mk/"
    "2oIUAAAAAAr4mJk5bmsaiy511ysmoRb6YLzk/gl8QL3SbtGxqJ25+FkZuR1fzVSt93Txx5ya+8+/ouPqExs80S7V682S0R5ccm2L"
    "hxiqTsa554XT39CJmI6o7XZ57thr8OvEnVZvL/wR3Hkzn3dlmJY5S/OXcwnNjjrMNU58cdbQsNV2HvbSoOzUtqa3jQXdzswrOlfn"
    "xwIy0t0lMZsduloY2Or6tXgT015+S8SUeiVEpuUEufJRfl+XBsbYmX3pP8iX49mPqUsrFvb5qyq0rIR7fhnX2fH9ZPlc+TBGzFuL"
    "57eQQ+QAAAAAutNwcjUMqONjRg7JJv784wikly25SaSSXqwRG6rnYuPg5ypWXTnwj0+8ljSkot+sVJrv8OUuPhyE9FbUcnEzHCnT"
    "dHqxFGXK6bbLbZ/Jtvj9kUCZhk6sLeFml/ZKdAy5Y3u+jqhpC6mvnNV9T+vJPZnwap1GPpNo+sMfRbquhe8quwYVe8acoZmBGfPH"
    "95Ht+Q2lnW8T0ndaY9+I9Rd+fiysonKTnXjzVXHP6r4aXHw4+RDKH1n0YdmbCrR55WTC1LojbSo2KTf4eIt9X1Xnz5BE/BZTjKE3"
    "GSaknw01w0wPkAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAL+OmZH8jy1Wfu68f3qpg5y4lbPjlqC9elccv05Xq"
    "0E7ct1Z36rrl2Dp0I25Uq4qjExqodl8oxj6vzb82+7Im0VjeWVKWyWitY3mU1+H3gXRCuvO3jbKyx8NafRPhR+Vk15v5R/aVGo4l"
    "3Yvq9lw70XjaL6qflH5z+iY9F0fStFx44+kabiYFSXHFFSi39X5v82Vl8l7zvad3rMGmw4K9nFWIj4Qv338+/wBTBvE5L8La+jAw"
    "G59nbZ3JU4axo+LfNrhXxj7u6P0nHh/t5N2PUZMc+zLh1XDdLq42y0ifj3/VA/iX4M6joFNuqaBOzU9NgnKytx/n6Y/FpdpxXxXd"
    "eqLjTa+uT2b8peL4p6OZNNE5MM9qv3x+qOsbVXDSLdMy8avKx31TocnxPHsf6UJefD47xfZ/J8MsHmt+WzHXU21xhZOqcIWx6q3K"
    "LSmuWuV8VymvyCFIAB9Vxc5qMYuTb4SXqBlXHP2zrS5jRHOoX4ZKNvuZuPqnylOPP1i/mgnpLevB/wAH92+KeoTzq5PD0pWv7Vq2"
    "WpSTl6xgvO2fyT4Xq0RM7NmPDbJPLo688OfA/wAO9k012Y2i1arqMV3ztThG6fPxjBroh+S5+Zrm0y76aelfiktOSgoJtQXZRXZL"
    "8vIhveLz5ApZ+NjahiyxNQx6czHmuJVZFatg/rGSaG6JiJ6oR8UfZp2XuWm3L2xGO2dUfLiqk5Ylj+Eq/OH1h5fqsyizmyaWtude"
    "TkjeWzdb8P8AdcdJ3ho1keiXX0xsarya/LqrsXZr5+j815ozid3Dak0nazAazRg0Zklp2U8nFlFTrlKDjOKf6Ml5dS8nxyvVEsJW"
    "IAABe6NpmVquasbFjFcRc7LLJdNdUF+Kc5ekV8f4tpBMRuudIt1Xru0jSHZZPPkqpQor5ncvSKfHV0vzcfJ9ufImImZ2hryZa4qT"
    "e87RHWUzbC8EMeuuvN3fa7bXw1gUT4jH5TmvN/KP7Syw6HvyfR4XifpbaZmmjjaP8p/KPzn6Je0fS9M0fHWPpWn4uDUu3TRUoc/V"
    "ru/zZ31pWvSNnj8+pzai3azWm0/Gf9heN8+b5M2kTkvwtr6PgjdG0SwW5to7b3HVKOr6PjXzf+fjH3d0fpOPD/byasmHHk96Hfo+"
    "J6vRzvhvMR4dY+iEPELwl1fbPVrO2cnIzsOh+8fT93JxuO/V938SX60eGvVepWZ9HantV5w93wn0oxaqYxaiOxefpPl4T8J+qO9M"
    "xf5a1C6GRnV1Zt/M6pXdoXWt/hlLyi3y+G+3Pnxzycb1cRvLG5NNmPfOi6uVdlcnGcZLhxafDTCFMAAXdgZS3SLMbRa9RzLq6JZD"
    "5xceSbsth3Ts4/RhyuE35vy54bRO3LdJHg54Q738W7qLI3Swdv4S9w9RyYt1VpecKYLjrl6tLhc/iZXa7ieHRxtbnbw/3ozpjtk6"
    "Ow/DXwH8ONj1V2Y2iV6tqMEurP1OMbrOr4xg10Q/Jc/M8jquL6nUT720eEOymCteqUE+mChF8QXZRXZL6IrW6IiD15ISoajh4epY"
    "k8TUsTHzcaa4lTk1RthJfOMk0ZVvak71naWM1iesIH8VvZd2Vuam3N2mo7Y1VpuMK05Ydj+Eq/OH1h5fqsvNHx3NimK5faj73PfT"
    "RPuuP987Z3j4d6nmbW3Di3YPv0pSg+J0ZEU/u21y8peX4l3XdPjuj1un1OLU07eOd4clomvKWAyNKvhpFGqVShfjWSddkq2+abO/"
    "EJr0bS5T8mueHymlvRty3Y4IAAF7pGJRl5sacrNpwqeHKy6xNqMV3fCXeUvgvV+q8wQ+74VX6pKnRKcx12yVVFcn1W2c9uGoru5P"
    "9FfHjuCZiObo/wAIPZhty6KdW8RL7sSEkpQ0nGnxa1/8Wf6H9mPf4teRvpi77PPazjcVns4Ofx/R0ptXam2tq4scbbmhYGlwS4cq"
    "KUrJf2pv70n9WbYjbo89m1GXNO+S0yzcm5fibf1fJLSRco/hk4/R8Aa7vHZO0t340qNybfwNR6lwrZ1KN0PnGyPE1+0iYierow6r"
    "Ngn+XaYcx+MXs06jolN2tbBuydVw6+bLNOs75VSXdutrj3qXw4Uvqab4tudXotDxquSYpm5T4937IGyr8/XdUx6syyp5bSod13Fb"
    "m0+E7Jvzfp1S7+XLNK/37TG5ePfiZNuNk1Tpuqm4WVzXEoyT4aa9GEKQAD1JvyAv9Fr015Ts1ay5Y9cOv3dK+/dLtxBPyjz6yfku"
    "ezfCCYbHtHZWpbuzrMrGx69M0x2Pm1qThBfqQ5fM2vLz+rOfNqK4o59Vrw3g+fXz2o5V8f08Ux7Z2JtrQYRlRgRysleeRlJWS5+S"
    "f3Y/kvzK3JqcmTrL2+j4NpNJG8V3nxnn+zZ+Xwo89l5L0RzrXcJHxk1VZNTpyaa76n5wtipxf5MRO3RjetbxtaN4+PNoW7fCzRNU"
    "rldpCWlZnmox5dE38HHzj+X7Drxay9eVucPP670c0+eJth9i33ft8voiTKxNY2drk6M/CqVjg4yqugrKcit+f1i+PNNNP4NFnjyV"
    "yRvV4nVaTNpMs48sbSxGbGrIycm/Aw7acZS6lBydnuot8JOXC579uWZuVaAAAF7pum5WfDJtqjCNOLU7brbJdMIL0Tfxb7JebbBt"
    "uvdIlrWp1UbZ0mi295V66cbHq5syJvyUuO8uPRPsu7+LImYiN5JttHPo6N8LfZswcemrUd/3yyslpSWmYtvTXD5WWLvJ/KPC+bOD"
    "LrJ6U+qsza6emP6p70HRdH0DEjiaHpeFplEVx0YtMa+fq13f5tnDa8252lwWta072ndkHy/Nt/UhjtD2MpR/DKS+j4IGrbz8Ptm7"
    "wplDX9AxMi1rtk1wVWRH5qyPDf58o20y3p7stuPNfHPsy5k8YfAHWNp0X6ztqy3WtGrTnbDo/wCk40fjKK7Tiv1o+XqkWGHVVvyt"
    "ylZ4NZXJ7NuUol0XVZ6d72m3Hry8HISWRjWdlPjykmu8ZLl8SXl802n1u2J2Y+dNnuvtEarFQ5OCm0+nlLnjny54a7BCkAALuBfa"
    "PHTftfVqssj7PCLk4UJddj9IpvtHn1lw+PgwQucLTs/cu4I4Og6RKeRlT4ow8ZSlwvhzJt8Jecm/i2TETM7QwyZKY6za07Q6J8O/"
    "Z003Fqrzd75cs7Ja5+wYljjTD5TsXeb/ALPC+bOqmnj+557VcatPs4I2jxlNGg7e0HQKFTomi6fp0F/7vjxjJ/WX4n+bOiKxXpCm"
    "yZ8mWd72mWW95Z//ADJ/7TMmrZRy6asup05dNeTVJcOF0FZF/lJNETG7KLTWd45I23x4IbF3JXZZi4H8hZ0lzG/AXTDn+tU/uv8A"
    "LpZqtgrb4LDT8V1GGdpntR8f1c1eJnhruXw/zYTz6Vfgznxj6hjc+6m/RP1hL+q/y5OTJjmnV6TSa7Fqo9nlPg13MytQ3HqGLVbC"
    "q/UJ8Uq3hRsvbf3XOTfEpenU+77ctmt2zO7FXV2U2yqthKE4NxlGS4aa7NNejCHwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAXel4GRqOS8fGjFyUJ2ScpKMYxjFylJt9kkkwRzHdm532XDlO29VR91j1Lv0pyb6Yr5tv6tjlHVMRNpiIdR+DXh1jbP0"
    "uOdn1Qs13Ih/Ozff7PF/5qD+P6z9X28kef1mrnNbs192H0ngnB66KkZLx/Mn7vhH5pE8kcK+ULcvFq/pcrHr/tWxX/MzjHeekT9G"
    "m+oxU968R84Ulqmmt8fyjh8/38f/AFMv4fL/AIz9Gv8AjtL/APtr9YXNNtdy6qrK7F8YSUv4Gu1Zr70bN9MlMkb0mJ8ub7IZn7gI"
    "C9oDw2pxqrd26DjKulPq1DGrXCjy/wClivRc/iXp5/EudBq5t/Lv8niPSHgtccTqcMcv7o/P9UOR1O3+RJ6RbXXdSrPe0Slz1US/"
    "S6X8JLjlPt2T80Wrx+/LZYXVWU2SqtrnXOL4lGS4afwaCHwBkqq9R0eOBq9M3j2WuVmLNNdfEX09aXoueUn8U+PIJ5xzSV7N/hPf"
    "4m7osydSd1W3tPlGefdF8Suk+8aYP9aXdt+keX5tETOzbhxTkn4O89LwMHS9Ox9N03Epw8LGrVVFFMOmFcF5JL//ALnzfc1StK1i"
    "sbQuEGQEHqAYBAax4m7G0LxC2tdoGu0cxfM8bJhFe9xLeO1kH/GPlJdn6NTE7NeXFGSNpfn/ALr2tkbB37l7b3Zgu2NEnCc6m111"
    "SX3L6n69uJLnt2afqbYVVqzS20tWzaq6cu2qm+ORXCTUbYppTXPaST7rn4MMVACriUW5OTXj0VztttkoVwguXKTfCSXxbAv76c3B"
    "zsjRcfJ9/wC8sjTbHGk5Qukn2iv1uJeXpyuV6MRG6LWikTMzydK+EPh/jbQ0tZebVCzXMiH8/Y+/uIv/ADUH/wCJ+r7eS73Wm08Y"
    "o3nq+Wcd41biGXsUnbHHSPH4z+UdzfTqUBwA4QD6AGAT4fK8wII8e/DqnFrt3boOMoVc85+NXHiMG3/SxXom/wAS9G+fJvis1mmi"
    "vt1+b3nozxy2SY0eonn/AGz4/Cfj4fREuj6bXqdGXXC5xz64e9oqlx03Rim5xT/XS7peqTXnwnXPcRzYphABlMXS+dDv1bKv9xUp"
    "e6xo9PMsi3s3FL0jGL5cvTmK82E7ct0n+zJ4RZHijuiWTqjuq23pko/brU2pXS840Qfo2vN/ox+bRV8V4j/B49q+9PT9WzFjnJL9"
    "A9KwMHStNxtN03Epw8LFrVVFFMOmFcF5JI8JkvbJabWneZWFYiI2hcmCQAACQIal4reH+3/Efad2ga9Ql5zxcuEU7cS3jtOD/jHy"
    "ku3wa7NFrMmkyxek+ceLXkxxeOb85PELa+vbB3XqW09XU6r6ZqM+iT93kV/ihZH9aL7NfD6pnv8ATaimoxRkp0lX2iaztLDaxptu"
    "nW0qU4W1X1Rupur/AA2QfqvmmnFr0aaN7FYgXGBRDIzKabcivHhOajK2znpgue8nx34XyAuNangWahJaTRZXiQShW7HzOzhcdcvR"
    "OXnwuy549OQS7H9l/wAG6No6VRuzceKp7jy61PHqsj/i+qS7dvS2Sfd/op8LvydOOnZ5z1eS4rxKc1pxY59mPv8A2TsbFIAAAAAB"
    "zj7Vvg3Rqmn5W/Nr4ar1PHi7dUxao9smtd5XRS/zkV3l+su/mnzqyU35w9BwniU1mMOWeU9J/Jyo1qWtzuvsseTbi4ylJykut1Vp"
    "R7esumPHz4XPkjnep5yxjXD4CHgF3pMcKWfUtSsurxOebXVHmbSXPEee3L8uX5c8ghuuwtrLee4r863Ehg6PRNOyujlLy+7VF+bf"
    "C7y8/N+bObU5/VV5dV3wbhU67L2rcqR1/RPOPRTjY9ePj1QppqioV1wjxGEV5JL0KiZmZ3l9FpStKxWsbRD2+2uip2WzUILzbJpS"
    "152rDDPnx4KesyztHi+cfIpyIylRYpqL4bXoTkxXxztaNmvTavDqom2G28Qqmt0gADEbs29p+5dInp+fDjzdN0V9+mf6y/5r1NuL"
    "LbHbeHHrtDi1uKceT5T4S58vr1PZe5r8TKqhOVfNV9MuXVk0y9H8YyXdPzT4a4aLrHeMlYtD5nqtNk0macWSOcff8WBvjzKV0KpQ"
    "qnJ9HPdL5c+vHKM3KpAXOmYWRqOfTg4tbsvvmoQivVv5+i+foDqr1fyhbYtDxbJ5EJ5X83TQ+qNtv4ItL9JvyX1+YnkTO3V2p4C+"
    "FWH4e6JHLzaq79yZdf8A0u/z+zxf+Yrfol+k1+J/JIqNRnnJO0dFJqdROWdo6JOOeHMEASkCAlIm000+GvJkbDlv2o/CKjTa7t87"
    "XxI14cpc6nh1R4jRKT7XQS8oNviS9G012fax0uomfYt8lnpNT2vYv8kB6dqluHg5mnyrhfi5UOJVTb4jNfgsjx5Sj8fVNp9mdyxi"
    "e5j5wnBrrhKLaTSa47PumEPkC60p4UdQplqMLp4kZc2xpaU5Jeib8ufLn0557gZDGxtR3ZumnD0zBhLMzbY1Y+Njw6YR9IxXwSS8"
    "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"
    "IQlCGJTKHd89UpTlKUv3pfkEzLqbwE0uOmeF+lvpSszOvLsfHn1S4j/uxied19+1mn4cn030ewRh0FP/AJc/9+TfGca6F5AhGuwf"
    "+1Nf93b/AAPR8S/pp84fPPRz/kK+VklHm30MJGieJGm11X06lXFL37ddyS85Jcp/muV+RecKzzaJxz3dHifSjRVpeuorHvcp8+6f"
    "o2LZubPO29j22ycrK+aZt+rj5P8AZwV2uxRizzEdJ5vQcD1M6nRUtbrHKfl+zMnItkEe1fpcenRNahFKT95iWPjzS4nH+Mi44Xf3"
    "qPF+luCP5ebzj84QvtzPowNRUsyp24l0JUZMEk5OuS4bjz+ku0l80i2eMidpfGLqEsPAzsSqEW8xRrla+VJVqXU4pf1mot/2QbpJ"
    "9krQoa546aI7oRnTp/vNQnGS7c1Rbh/vuBFujbp69rJDv5c+pqWr1oDH7i1XH0PQc7WMpdVWHRK1x5/E15R/NtL8yYjedkWt2azK"
    "DfDPbt3iNunUdx7nsnfjUzj76Ck4++sfeNSa8q4xXkvkvVs3WnsxtDjx09ZaZlMt+z9pX4P2Kzbek+46enpjjRi19JJdSfz5NXat"
    "4uqcVfBB+ZC7wt8WYLEusnp76JNSl3txLH3jL4uLT7/GKfqbffq5ZicWR0Y+Ofuy6l6P4r4mh2iAt9V0/H1bS8vScuCnj5tFmNbF"
    "+TjOLi/4iEWjtRs/LvV8O3TtVytOvXFuLdOia/rRk4v96NymmNp2Xur6Q6s7FhpqtyqcyiF+M+nmck1xKLS9YyUov+yCYWednX5v"
    "2eN8o9OPTGiqMY8KMI/L5ttt+rbYRu6j8DtMjpnhlpfEeLMtSy7Hx5ucu3+6ol3pKdnFHxfJ/SPUev4jk8K+z9P3bv6HQpHgFPN7"
    "4V6/+FP/AMLIv7st+lnbPj/7R+MIz0aOVk86Xi8J5jgptvt0x5ff5er+hTY4tb2K977FxS2n0+2tz/8AtbzHnO0cvj3R5t203bOn"
    "YVtN6lfbfVJSU5T4Ta/qr+BZU0tKTE98PnOu9KNbq6XxTEVpaNtoju82bOl5w9ACAg32ptMgpaJrMYpSkrMSx8efHE4/xkVvEKdL"
    "Pc+hmonbLgn4T+UoZ0jGyNRzadMoujCWTZGMVZNxg591Hn58vhP5la91EbvrMxc3TKalZY6nmUKcqozal0OXZTXz6VJL4cMEwlL2"
    "O9Br17x50SV8VOrTY26jNNc96o/c/wB+UGVXGss49Hbbv5NmGN7w/Q08EswIYzdes4+3tt6hreVHqqw6JWuHPHW/KMfzk0vzN+lw"
    "W1GauKvWUWt2Y3QF4UbYu8S916lubdls8nFpsj76HU17+1941Jr8NcY+i9OF6s9fxTVxwzBXBp42mfujx85c1K9u3NN+TsjZuTgP"
    "Bt2xpH2fp6VGGLGDX0kuJJ/Pnk8tXiOrrbt+snfzdHq67bbIDyIX+EvjHCGLkW2ac5VuXU+9uJY+8ZfFxfPf4xT9WeurMcW4fM2j"
    "2ufytHh5ubnS7p1+fZpr4/E8I6+oBZ65pmPrWiZ2jZkFPGz8ezFti/Jxsi4v+JsxZJx3i8dYndF43jZ+V1izNv7hnGMujL0/Kcee"
    "PKdcuO6+HK8j6ZS0WrFo71X0lV0rTJZ+fZPKU8XGhRPLtnGvjprSbXSn8XxFfNoyIjdin+IIdu+xdolem+D71Xo4u1fPttlLju4V"
    "/wA3FfTlTf5nTij2d3j+N5e1qez4Qm42KcA0Hxq3Zkbc0KnC0611ajqLlGFkX96mpfimvhJtqKfp3foY3ttC54Noa6nLN7xvWv3y"
    "1Dwn8NcPV9Mr1/cSssx725Y2KpuPvI8/0k2u7TfPC57+bfcxrXfnKz4txe+G84cHWOs/lCSbNhbKnT7p7X0xR445jW4y/wBpPky7"
    "MKGOJ6yJ39ZLKbf0fA0HSqtL0yqVWLVKUoRlNyfMpOT5b7vu/wCBMRtyc+o1GTUZJyZJ5yyBLSAc8e3RocMvYei7gjDm7T8940pe"
    "vu7oN/8AirX7TVmjluvuAZdstsfjG/0//rkm/UJX6Lj6dZXGTxrZzqt57qM+OYcfDlc/Vv4nO9XuqYdGDDQszMypxnkynGjFpjPh"
    "p/ilY18El0r4uXyCO5sPgtgRz9/4crFzDFhPJfb1ivu/7zRzau3ZxT8V36PYIy66sz/bvP0/d0QU76OECw1//Fdn1j/E69F9tHzU"
    "3H/6C/nH4rPQb6sbAvtumoxViXzb48kdOtx2yZa1rHPZU8B1WLS6TJkyztHaj58u57PXodfEMZuPznwyI4dMxvNvuZ39Kq9ramPl"
    "8Z5/hK/0/PozE1W5RnFcuEvP6/M5M+mvh97ouuH8Uw66JinK0d09f3XZzrIAo52LXn4WRg3JOvJqlTJP4SXH/MmJ7MxPgwyY4y0n"
    "HbpMbOTsmqVGVZRZ2lXNwl9U+D0ETvG75FevZtNZ7l9uDKxtQzKszHrddttMXkwUFGKuXaTjx6S4UvrJolE81HVdQsz5YynCFcMa"
    "iFFUILtGMf8Am25SfzbBM7u4PZw0avRfBnb9ajxZmVSzrXx3crZNr/dUUU+pt2skqLVW7WWfgkQ0NB8viNxB3iBq2du/etehYE+r"
    "Gpyfs+NXz92VnPErX+/h+iXzLjT464MXbnr/ALyXemxV0+L1luvWf0SVoGxdtaViRq/k7Hzb+P5zIya1OU36tJ9or5Ir8mqyXnrt"
    "CtyazNed99o8Ia54mbC016NkavomJDEycaDstoqXFdsF+LiPkpJd+3nw0dGl1Vu3FLzyl06PWWi8UyTvEvPBDcV2ZjX6Bl2uyWLW"
    "rcWUny/dc8OH0i2uPk+PQa7DFZjJHf1OI4IrMZKx16pLK5VhKXMXtvaLCGVtzcVcEpW1W4V0kvPoanD905fsLDQ25TVZ8Ptymrnr"
    "b+XRg6tj5GVTG/HU+m6uUeequS6ZJfPpb4fo+DvWUTtK50bE063WMj7Rb73AxqrruXL3crYxT6Evg5PpXHzYIiJlia1KVijFNyb4"
    "SXxCH6B7O0irQNp6TolMUo4WHVS/nJRTk/zk5P8AMs612iIeDz5Jy5LXnvllTJpANK8YNRyMTbtGJROUFm3Ou2UXw3CMeXH8+3Py"
    "NOaZiNl3wLBXJnm9v7Y3jz/ZZ+Hu0NCzNt4+pZ+LHNuyep8Tk+mtKTXSkmu/bu/mRjxx2d5buKcT1GPUWx452iPv+LY9L2homl6z"
    "DVMCiym2EJRVfvHKC6lx1JPunxz6+pnGOsTvCuzcS1GbF6rJO8eO3NnjYrwAEuOvah0paN4v5eXRFQjqNNWdHhdlNrpn/vQb/M4M"
    "9drvXcIydvTRHhyR1uS/EydczMrCTWPdc7IJx6eOru1x8m2jStJ6scEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGS"
    "3D9j+3VfYfde6+y0dXu/Lr91Hr5+fVzz8wmXYHhulHw+26opJfyZj/8AgR5fU/bW831nhn9Hi/6x+DYDS7hAjqjXYP8A2pr/ALu3"
    "+B6PiX9PPnD556Of8hHlZJR5t9DCRrXiPx/g9Hnz+0Q4/ZIsuFfb/Kfyed9J9v4KP+0fm+PDXn+Q7+fL7TLj/ZiTxb7aPJj6L7/w"
    "lv8AtP4Q2grHpES+1NGL8P8ACb46lqcOP/pzLHhn2s+TzHpXEfwdf+35S5oSL18+Z/dtunXYOhy02yPu68BU3Q7KSuU5OcmvhJy5"
    "TfoRDK0xyTJ7CMIPxX1Sb4646Jb0/nbVyRbo6NJ77tP1NayehDQfH+ydfhjlxh2VmVjwn/Z6+f4pGeP3mnUT7CL/AA3xvEy3QLbN"
    "m5Hu9PeTJWJW0x5tUY89prny6fkbbdnfm58cZJj2WzfYvHn/AN9f/wCYxv8A0MPYbOznYDc2wfFTcWQsrWcWrMyIU+6hOeZRFqPd"
    "pduPVsyi9Y6MLYstucugMGudWDjVWtOyFNcJ9+fvKKT/AHo0S7I6K30CX1Bv3kf7S/iEw/NHxghXX4r7thUkoLWctLj++kbY6KbJ"
    "78rDbk76MTVM2lQlbRiOEeZtSrjZJQlOK9eFLj0/Hz6EsY8WE9WEOythRjHY2gxh+FabRx/9NHoMPLHXyfGeJzM6zLM/5W/FmjY4"
    "nrIFLM/6nf8A3U//AAsi3uy3ab7annH4w0bw7ipazKTXeONLj9sUVuij+Z8n0r00tMaGIjvvH5t+4LTZ8veAAPfQCKfaejF7EwJP"
    "8S1KPH/058nFr/s483rPQ6ZjW3/6/nDnfBpybrn9lrsnZXF2Po84qK6nL5cJc8lQ+jwuNey9S1HUJ6nqkpzyMz+e95KCiprnjlJJ"
    "Lj7rXbt2CZ3nnLoD/wDZ/Rg/FbWZPjrjolnT+d1XJQekUzGmr5/lLfpvfdvnjHcARv7SFtlfhbkQhyo25mNCf9nrb/ikXfo/ETrY"
    "37on8GrN7qKfDDF8Vbdu2WbJyPdaa8qfWlbRFu1KPV2mufLp+R6DiV+GxliNVHtbfHp8mmkW/tbUsH2hv/fX/wDmcX/0OD1nAvD7"
    "rM9srXd0eHfi5uXLWbreJVm5UKfcwsnmURajy2l93j1bO3TcV4Xpq9nFO0eUsZx3nm6QwYWVYOPVa+bIUwjPv+kopP8AejxN5ibT"
    "MdN3TWNoVjBL6r/HH+0v4gflx4vQrr8Vd2wq46I63mKPH99M+k6OZnT49/CPwVd/elY6pbk2bY0m2yDrUVdjRn7zvbXGaml0/CMp"
    "tc+v5HSTPKGEX4lyGL9CPZqjCHgTtJQSSeJNv6u6zk66e7Dw3FP6u/n+SRDJwAEAe0ZZZLetFcueivTIdH5ym3+81ZOr2fo9WP4a"
    "Z/8AlP5Jy0GumnQdOpx0lVDDpjDjy493Hg2vI57TbLaZ67z+K9DUAAAEQ+2BGD8B9VcvOOZiOP195x/Bs15fdWnBp/8Ay6+UuKNq"
    "21w1hY91cra8uqzGcIw6pNzi4x4XxUul/kcz21eq113FpwdWyMLHvd8KZ+7dnCSlJdpNfLq54+XARPVv3s8KP+FWfJ8crBfH+3A4"
    "df7keb03or/U3/6/nCcSse7CBYa//iuz6x/idei+2j5qbj/9Bf5fixehYccqcp3cyqrfaPPZyZ36zPOKIivWXneBcOrq7zfLzpXu"
    "8ZlnZ4uNOv3csepx+HSkVUZckTvFp3exvodNenYnHG3lDXJRen6ulFtquxcP4xf/ANmXMTGowc++Hg7VnhvEdqz7sx84nx+TaShf"
    "RpAPY/jj/aX8QR1cq7uUY7r1ZR8lm3cf7bL/ABe5Hk+T66NtTk2/yn8Vfa2o4Gm235OViztya49eJZF9oWKMkupPs1y0/inFGbmi"
    "YhhfNsIfop4exhDYG24V/gWkYqjx/cxKPJ79vN5/L78+cs6YNbyTcYuS80m19eAIH8HIxt8QsadveapvnHn9bp/+7LnW7xhmI+C+"
    "1/2E7fBPBTqJ5bGM6pwsXMJQkpL5NPkjoII8F3KO/sWNfPS8e9P+z0f/AGRda77KfkvuIc8E7/BPJSqCAJQN7bCX/s60VtfeWrtJ"
    "/L3Mv/RHboffnydvD/tJ8nIyLJbM1k4FFm3KtWx4W0+6shi3KSbjZa/eScov0SjGPK+LCduW6223FS3Hp0ZJNPLqTX+uia9WrL7k"
    "+T9Dbv6az+2/4lo8DHR8AAMRu7QaNw6PLBts91ZGXvKbeOeia7d16pptMwvXtRs7NDrLaTLGSOcd8IyrlvDY1s0q5RxHLltx97jT"
    "fx5/Rf7Gc8dvG9NMaHicdfa+lo/VvOzN7Ymv2rCvp+x57i3GHV1Qt48+l+fPyf7zdTLFuXeo+IcKvpY7dZ3r98ef6trNqpAAHL/t"
    "nRit2aBJJdT02Sb/AP8ALI49T1h6bgc/y7+f5IV17FoxMjHhRz0zxKLZcy5+9OuMpfvb7HMvZhjggAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAXmBkdVwIYuJp2TXOc4ZmP71uUeOmSnKEor48dP7wnZ1d4J6hHUfC/Q7U05UUPGn8nXJx/hx+083radnPZ"
    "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"
    "q38Dp1+WNopDq4lljaMfzlLJWKkCXN3tv6rBaftnQ4yTslZfmWL4JKNcX+3r/Yd+hrzmVhw+vO1nL8YylJRim23wkkWCzZhx1yc5"
    "bc4ubpnNyxE12nHmUvq1w/n6BPPoxuDkSxc6nKh3lTZGxfVNP/kTE7MLR2omH6H4eVXnYdGdTJSryaoXQkvVTipL+JZ7783gbVms"
    "zWe5VJYgHzOyuE4QnZCErH0wUpJOb454XxZDKKzbfaOj7lFtSg4NqS4cXHnn5cepOzGJ70KajRRi+JsaNFUVXDUKlVGt9oy5j1RX"
    "yT6kccxHrOT2uK9r8O7WbrNZ33TXLjqfHlz2Ox4p4AA5N9r/AFKOX4lYmnwkmsDTa4z+UpylY1+yUTi1M73eq4LTs4Jt4yiPWcG3"
    "TdQtwbpwnbS1Gbhzwnwm1+XPH5HOuZjaVkEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAF9j4uXmafkXwn10YKjKcHP"
    "vCM5ccpfDlrnj4oJ2TP7Le5YVX5+1MmxL3z+14nL85JcWRXzaSf+qyp4nh3iMkeT2HorrYra2mtPXnH5p9Kd7c4BHVFm083G07X4"
    "5WXNwqUbIuSi3w32XZHp9bitlwdmnXk+acG1WLS6yMuWdo2lu0t26Co8/bJP5KmXP8Cl/wDHaj/H74exn0h0Ef3/AHSxGsb3r6HX"
    "pePLrfZW3LhL6R9fzOzBwqd98k/KP1VWt9KaxXs6avPxn8o71rtjbmVn5i1LVozVLl7zpt/HdL4tekf4m3V62mKvq8XXpy6Q5uFc"
    "FzanL/Earp159bT8fh+LfShe4e9/zA5M8Ytfe8PEi9YE1bjUyjg4bckoyUXw5cvslKTb5+HB6TR4fVYoies85fL+N62NZq7Wr0jl"
    "Hy/dp+vU4ONqU8bT75ZFVSUHc32tml96Uf6rfPHrxwdSolZ02Tqn11zlCXDXMXw+64CGa023Utpa/o2u4lkPf1Spz8O2uXMZdMue"
    "PqpRcWvimGUb1mJfpNtHXtP3TtnTdx6XNSw9Rx4318P8HP4oP5xknF/Q1TGy3paL17TKkMniA0Xf3hjoe6sqeo122aZqc/6S+qKl"
    "C5/GcHxy/wCsmn8eTOuSYab4Ytzho0fBXclDdeNufBhT/V99D/dXYz9ZHg1fw9o6S2LYvhH/ACBuHE13N3BPJysWfXCFFHTGT4a4"
    "lKTcmuG+y4MbZN422Z48HZneZSjxwjW6AJRH7WO9a9o+EudiU3KOpa6pYGLFP7yg1/PT+ih93n4zRlWHNqcnZpt4uGdChpyWTmal"
    "KM66Km6sbqalfY+0V28or8Un8Fx5s2K2PixafD8ghkNSzcjVY0TtpTtxsaNVlsE+Zxj2jKfzS6Y8/BIJmd0xezFuOEJ5+1sizh2P"
    "7XiJvzaXFkV+SjL/AFWWWgydaS8L6YaGZimrr3cp/Kfy+acizeFGQPm6LsosrT464OPP1XBExvGzPFfsZK38JifpLAbZ29dpGbLI"
    "syq7k6nXxGDT8137/Q5dPppxW3mXqOO+kePimCMVMc12tvvMxPj+rYvM63lDgDz5Aepc+XAHJ/jRuSvcu/MvJx7OvDxksXGa8pQh"
    "zzL85OT/ADRR6nL6zJMx0fWeAaGdFoq1t7085857vlDXdxZuPmZNUMKqVWFjVRox4ySUnFd3KXH6UpOUn9ePJHOu5nd5tvMxcTUk"
    "s+r3uHdXKjISipSjCS46o8/pRfEl81x6giX3trWcvbm59P1zTbOMrT8qvJol5cyhJNc/J8fvNeXHGWk0t0nkRO07w/UTZ24NP3Xt"
    "bTdyaVNTw9Rx45FffvHld4P5xfMX80fN8+G2DJOO3WFnS0WruyppZAEeeInhPoO7MuzU6LrNJ1Sz+kvpgpV3P4zg+OX/AFk0/jyX"
    "Wg43m0lfV2jtV+Pd5S1XwxbnDQY+BO6KG6sXdWDCn+r7+v8A3V2/eW8+kemtztjnf5NfqbeLZ/D7wZ/wc3Jh7hz9xWZWXiz64V0Y"
    "/RGT4aalKTcmmm+3Y4Nfx7+Iwzhpj2ifGf05Mq4Zid5lLR51vAIY9sLfFW0fCHM06i5R1PX+cDHin95VPvdP6KP3efjNFzwTSzn1"
    "MX7q8/0aNRfs12cD6RqE9KsuyKqYyusonVTY217py7Ocfn09SXw5580e5cMclhzzLngIZTNq0+zRMTLxJxqyYN05VEp8uUu7jbH+"
    "q12a9HH+sglOHsTbzr0jeuZtLNt6MfXIReN1PssmtNxX+tFyX1UTditz2UXHNNOTFGWOtfwdkG95MA+L6qr6bKbq4W1WRcJwnHmM"
    "ovs00/NBNbTWd46os3L4L6bl3zu0LU5afGT5+zZFbtqXyjLnqS+T5MJpE9HotN6RZKRtmrv8Y5T8+78GIq8Fdas4rytx4MaV6Rrt"
    "n/utpEernxdM+kWGOdcc7/KEo7H27Vtbb1WjU5l2XCuydnvLIqPeT5aSXkuf4mcRtGzz2u1c6vNOWY2/ZnCXIfRcgcS+1luize3i"
    "1Vt3Rm8qjR19gpVb5VmRKXNrX+txHn+oc+W287PZcG0s4sHanrbn8u5C2TlZLxq9Pst6qcec3CEWulSlx1PlefPSu/wSNS2VdCx8"
    "PL1GvGzsl4tVvMFd26a5tfdcv6vPHPwXLCYfeFbmaDr1dyj7vLwchNxb8pwl3Xb6cGN6xaJiW3Bmtgy1yV6xO7qHSc/H1XS8bUsO"
    "XVRk1K2HyT9H80+V+RQ2rNJ7Mvq2DNXPjjLTpPNdGLcsNf8A8V2fWP8AE69F9tHzU3H/AOgv5x+K32x/1W7+8X8DdxD36+Th9F/s"
    "MnnH4Mv6Fe9M1nXv8bT+kP4F3ovsI+bwPHv+Qt/9WzFI9/IQNK8ZNdho+z7saE0srUecetLzUP05fs7f6x1aTF28kT3Qo/SDWRp9"
    "JNYn2r8o8u9Bm38HFysi2/PudWFi1O6/pklOfpGEOf0pSaXyXL8kXD51EbzzYyb4kEMhrOovVXjW21dOTVRGm63q59909oya+PT0"
    "xfx6eQmZ3dFexdu+Hu9T2Rl2pTcnn4Kb/F2StgvyUZcfKRwa3H0vCs12LpePJ0sV6uAhid0be0vceAsTU6XLobdVsH02VN+sX/FP"
    "szZiy2xTvVuw5r4bb1R3d4UarjZEpaVuGqMJfpTjZVPj59DaZ3xr6THtV/NYxxKkx7dV7ofhNjV5KyNd1SWYueXTRFwU3/Wm31P8"
    "uPqYX187bY42YZOJTMbY42STjUU42PXj49UKaaoqFdcI8RjFeSS+BwWmZneVZNpmd5VDEPzS+b8kShwf7QO8a96eJuo6hi2e80/G"
    "4w8J89nVXyur/Wk5S/MudPj9XSIXmmxerxxHe0zR8m7Tc2jVK8aNvuLOa3ZFuHWlyufi0+Hx8vgbnTHLmp4WoZOJqdOpVTbyarVc"
    "pSfPMk+eX8eX5hETz3U8ufvMizJjjxphbOU41xT6YpvyXPovIDsP2Y9017h8M8bAstTzdFf2S2L83X3dUvp08x/1DuwX7VNvB5Hi"
    "2n9VqJtHS3P9Uom9VgGs782vbuWnF91qCxp4zk4QnX1Qk3x35XdPtxz3NeTH21nw3iEaObb13iWrf4Gb3Vf2b+Xo/Z324+3W8cfT"
    "jk1erv03Wv8A5Th+/a9Xz/6w2DZex8XQclZ+VkLMzkmoNQ6a6ufNxT7t+nLM6YorzlX8Q4tfVV9XWOzX75beblQBClm5WNg4V+bm"
    "2xpxceqVt9kvKEIrmT/YiJmI6sq1m0xWvWXBu8dazd4b41TXlTOd2ZkTyI1qPU4VxXKXHwjCK5+hW3t2pmXutNhjDirjjuYLOyrs"
    "3Luy8ifXddZKyyXHHMm+WzFuUAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAF3pufkYFlsseSXvqZ02RlFNShJcNNP9"
    "vyaT9AmJ2XGDfqm39VwtSpduJlV9GTjz480+8ZL4p/8AqjG1YvE1no2Yst8N4vSdpjnDrjw33jp+9NvV6hiuNeVWlHMxue9Nn/6X"
    "5p/l5o83qdPbBfaenc+o8M4lj1+Ht16x1jwn9GznOsmBs2joM239lsjz+rfI7o4lqY7/ALlJb0d4fM+5P1l8w2foSfLx7pfJ3yJn"
    "ieonv+5jHo5w+P7Z+ssjgaPpeDJSxcCiua/T6eqX7XyznyanNl9+0rDT8N0mmnfFjiJ8e/71+aHaARP4+eINeg6XbtzSr+dWy6+m"
    "+UH3xapLvz8JyXZL0Tb+BY6DS+snt26R97zHpDxeNPjnT4p9uevwj9Zc96vp9Gn4ONGy/rz7Y+8tqg040waXQpP9d+bXouOe/KV6"
    "+fzDEhABkMOWdqf2TRq7k4+9fuIWTUYxnPhP7z8ueF68chPXknr2TPFmOzNXs2Luu6WNpOXkP3F1/wB1YOS3w1Pn8MJNJP8AVkk/"
    "LkxtG7o0+b1c9mejs7yfD8zWsgDwBz2AIABYbg1jTNv6Jl63rObXhafh1uy++x9or4Jesm+yS7t9kIjdja0UjeXAHi9vzJ8VvEeW"
    "o5mRHTNKrTowq7pcxxsePL5aXnOXeTS85NJehtiNlXkyTktvLQNVnhzzrXp9V1WJzxVG2XVPhLjmXHbl+fC7LnglqWoF/oOp26Tq"
    "MMuuEbYcOF1M/wAF1clxKEvk1+zzXdBMTs+9N1HJ0vWadX0qVmNPHv8AeY8m+pwafKTfbnt2fxJraazEw058GPPjtiyRvExtLrLw"
    "93bgbx0CGo4nTXkQ4hl43Pemz4f2X5p/l5pl7gzRlrvD5HxXhmXh2f1d+cT0nxj9Y72wm1WveSQ5IHnBI+gPlkCLPHjf1eh6Xbtz"
    "S7udVy4ON8oPvjVNd/pOS7L4J8+qOLWZ+xHYjrL1fo1wadTkjU5Y9ivT4z+kffKA1dptGgzrjWr9QyZ8SlKHbHri+V0/GUn5v0iu"
    "P0nxUvpPLZiQgAyyemX7dXKjj6ljWefdrJrl+5Sg/pzF/FdyeWyfPY48ZaNp6i9j7mylVoefd14eTZLiOHkS7NSfpXPty/SXfybK"
    "HjXDZz19djj2o++G7Bl7E7T0duni3eAAASBABjdz67pO2dAzNd1zNrwtOw63ZfdPyS9El6yb7JLu32NuHDfNeKUjeZY2tFY3l+cv"
    "jh4kZnid4gXa9mQto02rijAxFJc0Y6fl8OuXeTfxfwSPoGg0VdHijHHXvn4q695vbeWm7g1P+U81WQpVGPVBVY1CfKqqj+GPPq/N"
    "t+rbfqdrGZ3Y4IVMeVcb4O2Ep1qScoqXS5L1XPp9QMrqKr0bWMfN0TUJTq5jk4d0ZJW1NS5Sml+GyLXf6crs0C9YtExPSXdngH4o"
    "4PiVtaNl1ldOv4cIx1LGT45fkroL9SX+63x8Oeulu3HxeI4joLaXJy92en6JIMlcAAAAABEXtJ+LGP4f7bnpel5EJbm1CprGhF8v"
    "ErfZ3y+D/UXq+/kjC9+xHxWvC+Hzqb9u3ux9/wAHEru1TRMq9XQlRk5OP0ydiTsjCxJtpvvFyi+OfPiT+JyvZ9OTFN8vkAgMppWm"
    "R1LAy5Y9/Objx96sZrvbUk+twfrKPm4+seWvJhMRu3nwY3rXpWQ9v6paoYV8+rHtk+1Nj80/hGXb6Pv6s4tXg7cduvV6f0f4tGC3"
    "8Pln2Z6T4T+kpvfZ8MqnulHMx45WPKicpRjJptx8+z5NuLLOK3ahya3SV1eGcN5mInbp8HxgYdeHXKFc5SUpcvq4Ms+ec0xM9zVw"
    "/h2PQ1tSkzO8781zwaVgsMzS6crJd87bIyfHaPHHY6sWstip2IiFLrOCYdXnnNe0xM7dNu5fnIultqedh6Zp92fn3xoxqY9VlkvT"
    "5L4t+SXqZVrNp2jq1Z81MGOcmSdohzpuzWs7e+7FOqtpWSVGJRKSSrhz25b7Jvzb+voi6wYYxU7L5nxLX212eck8o6RHhH+9WE1m"
    "nDxtQsx8HKeVVXxH33TxGckvvOP9Xnnjnu1w3wbldKxAyGgajHTdQV1tEcjHnF1ZFMvK2uXaUefR8d0/RpP0CYnZW0HWcvbu5sbX"
    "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"
    "zTsce8uOe7XPr5+ZyvQQutwajHUs/wB7VRHHxq4KrHoj5VVx/DHn1fq36tt+oTM7scEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAB6nwBdXajm34FGn3ZErMaiUpUwl393z5qL80n58eXPfzAu8vB0+OnRzMHVqrmlFW411brtjJ+fHnGUefVPn4pBO0"
    "Mxtvde/NCwo36PqOq1YKbSTjKyjt5riScTTk0+LJztV3abiWr00fyrzEfWPvbJjeOm+a4KM3pd7/AFp4fDf+y0c08Nwz4/VZ19KN"
    "dHXafk+b/GfxCz7Y4uJbiUXWyUIRxsKPW2/JLq57k14dgjrG/wA2OT0m19+kxHlH67tV3pm7oy7a57m1S7Kvny41W5aslXx8YJtQ"
    "+nCOqmOlPdjZUajVZ9RO+W0z82O1HO094FeHp+nRqX3ZW5F0veXWSS7pPsoR7+SXPly2bHPMsW22EPAAAAB6nwBeY+RTkahC7V55"
    "WRV2jY4WL3nCXC4cufLt2fouOwT5r6rOu0LV6sva+vZtdnClDIp6sa6D5/C+H5/RtA32nlKVMXx18b9sY8P5Tz55ePz0wnqWBC1S"
    "fwViScv9pmPZhvjPlr3srX7S3jDlYbvxtI0iVXS376vSZyXC83z1Ndh2YZfxWTZqup+MnivvKF+Plb3jpeIkveRptrwocP0+4lOX"
    "0XJO0Nc5r36yjdX0Y2sWXZHutWhGcuXOVihc/ST8pNc9/Rslq71DVdQyNRynkZHuk+FGMaq41whFeUYxiuEkCZ3WgQAAAAC+0zVc"
    "3T68irGtXucmHRfTOKlXYvTmL7NrzT80/LgJidlXSNPxs+NkJapi4eQmvdQyeYwsXfn7/dRf9rhfMEMtt7eO89Bsni6PrOYoVc80"
    "xl76pJebUXyuPmjbTPkp7sq3V8I0WrnfLjiZ8ek/WGy0eN+9qo9Nn8l3SXm54fD/AN1o3xrsseCpt6JcPmd47UfP9d1LO8aN95FT"
    "VOThYifbqpw48/tlyRbW5Z72eP0U4dSd7Vm3nM/ls1/WL9ya/hPVte1z3tXS50rMzE5Wccriutcvz9eEvmc9slr87TuvNNosGlrt"
    "hpFfJi9L1eWmY9rxMahZs3xHLmuqdUeO6gn92Lf63Da9ODB0xOzFt8vkIeAAAAABltT1OrUcSr32DRXmwaUsmn+b97FLj78F91y/"
    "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"
    "MJPzlCNkX0v6cANS8YvEDVcvWMrVdelnWavpk9KyFdTBwhjSkpOuqKSjWuUvwpAR++7AmTwErr2ZtfcfjDnVx97pMHpugRmu1mpX"
    "xaU18fdVtzf1RKUPZF1t907rrJWWTk5TnJ8uTb5bb+LZCFMDLbT3Jr21Nap1nbmq5el59PKhfj2dMuH5p+jT9U+UwN+1P2gfFLNw"
    "L8SGv0YEsmPTk5Gn6fRi5Fy9eq2uCl+xoCLbLJ2Tc5ycpSbbbfLbfqBeaFq+qaFq2Pquj6hk6fnY0+unIx7HCcH8mgJSXtJeLqo6"
    "f8IcR5PT0/bP5LxvtH1950c8/MndO6Ldd1bU9c1bI1bWM/Jz8/Jm7LsjIsc5zl8W2QhsO3N852heHm5tn4lMJU7injfabZtP3cKZ"
    "OXEVx+KTa789kn25fKDUW+W2B4B9VycZKS80+UBMdntK+KNklK3L0OyXCXVPRMaUmkuFy3Dl+QN2N172gfFfVtPs0/8Awolp2LZF"
    "xsr0zFqw+pP4yqipfvG5ui+yyy2cp2TlOcm5SlJ8tt+bb+IHwBsuwd97t2Jqc9Q2prmVpd1sVG5VtOu6K9JwknGS+qA2fd3jr4mb"
    "n0O/RM7X4Y2n5C4yKNPxKsRXr4TdcU5L5N8ARm+4Ge2huzWdqrVlo99VX8radbpuX11Rn1UWcdUVz5Psu67gYEDN7H3RrGzNz4e5"
    "NAyIY+pYbk6bJ1RsUeqLi/uyTT7SYGHuslbbKyT5lJuT+rAy20N0bg2lrVes7b1fL0rPrTUbsefS2n5xa8pRfwaaA3/WPaH8V9S0"
    "y/AluSvDjkR6L7sHBpxr7V6p2VxUv2NARTOcpScpSbbfLbfPIGc0rdms6bs7WNqYt9UdL1i2i3MrdUXKcqW3DiXnHht+XmBgoteo"
    "Gd33uzWd6bgnruvX1X51lVVMp11KtONcFCPZdvwxQGGxMi/FyK8jGusouqkp12VycZQknymmu6afqgJVp9onxaqwVR/hPCy9V+7j"
    "nWYFEstR+CucOv8APnkG7TLt87kyNq6ltvK1GWThanqENRzJXx95bbkRi0pux/e8n8QNZ54fYCQdieM3iLszSVo+jbglLS0244OZ"
    "j15VEH/VjZF9P5cAY3xF8St67/so/wAKNcuzKMb/AKvjQhGqintxzGuCUU/nxyBqEePUDO763XrG9Nw2a/r19V2fZVVVKddSrTjX"
    "BQj92Pb8MUBhce67HvruotnVZXJThOEnGUZJ8pprumn6gSnh+0L4q4+LVXLcGNl5FEeinNy9Nx78qtfK6cHLn5ttjcR1uPXdY3Hq"
    "9+r67qWVqWfkPm3IyLHOcvzfovReSAxybT5T4YEqaD7QXippOl06ctx16hj48VGj+UsKnLnWl5JTsi5fvG6d2ob/AN+bu35qVeob"
    "r1zK1O6qLjTGxqNdMX6QhFKMV9F34CHx4fb13BsTWbtX23lwxcy7FsxJznTGxOufHUuJJr0XcDXGAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAutJwcvU9UxdOwKJ5G"
    "XlXQpoqguXOcmlGK+bbQEpe0PqGLos9F8KdGuhZp+0qHXm21v7uTqVnEsmz59L+4ufLpYkRGAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAL3RdU1HRdTx9T0nMvws7Gn10ZFE3CdcvjFryfzAtsm63JvsvvsnbbZJznOb5lKTfLbfq2w"
    "KYAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA94fHPoB4AAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAHvL4457AeAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAA//9k="
)

# ---------- Los 7 derechos: flashcards ----------
COLORES_CARTA = ["#FFD6E8", "#FFF3B0", "#CFF5E7", "#D4ECFF", "#E5DBFF", "#FFE5CC", "#FFD6E8"]
ALTO_CARTA = 660

PLANTILLA_CARTA = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&family=Open+Sans:wght@600;700;800&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: Verdana, Geneva, 'DejaVu Sans', sans-serif; color: #4A4063;
         background: transparent; padding: 0 10px 16px; }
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
  .dorso p { font-size: 15px; line-height: 1.55; }
  .video { width: 100%; aspect-ratio: 16 / 9; flex-shrink: 0; border-radius: 20px; overflow: hidden;
           background: #000; border: 4px solid #fff; }
  .video iframe { width: 100%; height: 100%; border: 0; }
  .detalle { display: none; background: #fff; border-radius: 20px; padding: 12px 16px; text-align: left;
             font-size: 14px; line-height: 1.55; }
  .detalle p { margin: 0 0 10px; font-size: 14px; line-height: 1.55; }
  .detalle p:last-child { margin-bottom: 0; }
  .fila { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; padding-bottom: 6px; }
  .boton { font-family: inherit; font-size: 17px; font-weight: 600; color: #4A4063; background: #D4ECFF;
           border: 3px solid #9CCBFF; border-radius: 999px; padding: 6px 18px; cursor: pointer;
           box-shadow: 0 4px 0 #9CCBFF; }
  .boton:hover { transform: translateY(-2px); }
  .boton.rosa { background: #FFD6E8; border-color: #FF9EC4; box-shadow: 0 4px 0 #FF9EC4; }
  .frente .num, .frente .pista, .boton { font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif; }
  .frente h2, .dorso h3 { font-family: 'Open Sans', Arial, Helvetica, sans-serif; font-weight: 700; }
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
    if (!visible) d.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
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
        "__DETALLE__": "".join("<p>" + html.escape(p) + "</p>" for p in d["detalle"]),
    }
    salida = PLANTILLA_CARTA
    for clave, valor in valores.items():
        salida = salida.replace(clave, valor)
    return salida


# ---------- Juegos ----------
NOMBRES_CORTOS = ["Tener derechos", "Educación", "Información", "Participación", "Justicia", "Trabajo", "Dignidad"]

# (situación, derecho correcto, explicación)
SITUACIONES = [
    ("Marta quiere ir a la escuela para aprender a leer, escribir y descubrir cosas nuevas.",
     "Educación", "Todas las personas tenemos derecho a aprender."),
    ("Luis quiere saber en qué se gasta el dinero del gobierno, porque es dinero de todos.",
     "Información", "Tenemos derecho a conocer la información pública."),
    ("Los vecinos del barrio se reúnen a votar y a opinar sobre la nueva plaza.",
     "Participación", "Todas las personas podemos opinar y decidir cómo se gobierna."),
    ("Una jueza escucha a todos por igual para resolver un problema de forma justa.",
     "Justicia", "La justicia debe ser igual para todas las personas."),
    ("Carmen trabaja en un lugar seguro y recibe una paga justa por su esfuerzo.",
     "Trabajo", "El trabajo debe ser seguro y tener una paga digna."),
    ("Nadie debe ser tratado mal por su edad, su color de piel o el lugar de donde viene.",
     "Dignidad", "Toda persona merece respeto por el simple hecho de serlo."),
    ("No importa dónde vivas ni quién seas: tus derechos deben respetarse siempre.",
     "Tener derechos", "Toda persona tiene derecho a tener derechos."),
]

CSS_JUEGO = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&family=Open+Sans:wght@600;700;800&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: Verdana, Geneva, 'DejaVu Sans', sans-serif; color: #4A4063;
         background: transparent; padding: 0 10px 16px; }
  .tablero { max-width: 640px; margin: 0 auto; background: __FONDO__; border: 5px solid #fff;
             border-radius: 32px; box-shadow: 0 8px 0 rgba(74,64,99,.25); padding: 20px; text-align: center; }
  .barra { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;
           margin-bottom: 14px; font-size: 19px; font-weight: 600; }
  .pildora { background: #fff; border-radius: 999px; padding: 6px 16px; }
  .boton { font-family: inherit; font-size: 18px; font-weight: 600; color: #4A4063; background: #D4ECFF;
           border: 3px solid #9CCBFF; border-radius: 999px; padding: 8px 22px; cursor: pointer;
           box-shadow: 0 4px 0 #9CCBFF; margin-top: 10px; }
  .boton:hover { transform: translateY(-2px); }
  .boton.rosa { background: #FFD6E8; border-color: #FF9EC4; box-shadow: 0 4px 0 #FF9EC4; }
  .mensaje { min-height: 34px; margin-top: 10px; font-size: 16px; font-weight: 600; line-height: 1.4; }
  .confeti { position: fixed; top: -40px; font-size: 28px; pointer-events: none; animation: cae 2.4s linear forwards; }
  @keyframes cae { to { transform: translateY(110vh) rotate(360deg); } }
  __EXTRA__
  .boton, .pildora, .barra { font-family: 'Fredoka', 'Comic Sans MS', 'Trebuchet MS', sans-serif; }
</style>
"""

JS_COMUN = """
function fiesta() {
  var e = ['🎓', '📚', '✏️', '🎒', '📖', '🖍️'];
  for (var i = 0; i < 30; i++) {
    var s = document.createElement('span');
    s.className = 'confeti';
    s.textContent = e[i % e.length];
    s.style.left = (Math.random() * 92) + '%';
    s.style.animationDelay = (Math.random() * 0.9) + 's';
    document.body.appendChild(s);
    setTimeout(function (x) { x.remove(); }, 3600, s);
  }
}
function mezclar(a) {
  a = a.slice();
  for (var i = a.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1));
    var t = a[i]; a[i] = a[j]; a[j] = t;
  }
  return a;
}
"""


def juego(fondo, extra_css, cuerpo, script, datos=None):
    """Arma el HTML completo de un juego. `datos` reemplaza marcadores __X__ en el script."""
    for marcador, valor in (datos or {}).items():
        script = script.replace(marcador, json.dumps(valor, ensure_ascii=False))
    pagina = CSS_JUEGO.replace("__FONDO__", fondo).replace("__EXTRA__", extra_css)
    return pagina + cuerpo + "<script>" + JS_COMUN + script + "</script>"


# ----- Juego 1: Memoria de derechos -----
MEMORIA_CSS = """
  .rejilla { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
  .c { height: 104px; font-family: inherit; font-size: 40px; color: #4A4063; background: #FFD6E8;
       border: 3px solid #fff; border-radius: 20px; cursor: pointer; padding: 4px;
       box-shadow: 0 4px 0 rgba(74,64,99,.25); word-break: break-word; }
  .c:hover { transform: scale(1.04); }
  .c.vol { background: #fff; }
  .c.nom { font-size: 12px; font-weight: 600; }
  .c.ok { background: #CFF5E7; border-color: #7ED9B8; }
"""
MEMORIA_HTML = """
<div class="tablero">
  <div class="barra">
    <span class="pildora">🎯 Intentos: <b id="n">0</b></span>
    <span class="pildora">⭐ Parejas: <b id="p">0</b> de 7</span>
  </div>
  <div class="rejilla" id="rejilla"></div>
  <div class="mensaje" id="msg"></div>
  <button class="boton rosa" onclick="iniciar()">🔄 Jugar otra vez</button>
</div>
"""
MEMORIA_JS = """
var PARES = __PARES__;
var abiertas = [], bloqueo = false, intentos = 0, aciertos = 0;
function iniciar() {
  intentos = 0; aciertos = 0; abiertas = []; bloqueo = false;
  document.getElementById('n').textContent = 0;
  document.getElementById('p').textContent = 0;
  document.getElementById('msg').textContent = '';
  var cartas = [];
  PARES.forEach(function (par, i) {
    cartas.push({ id: i, t: par[0], nom: false });
    cartas.push({ id: i, t: par[1], nom: true });
  });
  var r = document.getElementById('rejilla');
  r.innerHTML = '';
  mezclar(cartas).forEach(function (c) {
    var b = document.createElement('button');
    b.className = 'c'; b.textContent = '❓';
    b.onclick = function () { voltea(b, c); };
    r.appendChild(b);
  });
}
function voltea(b, c) {
  if (bloqueo || b.classList.contains('vol') || b.classList.contains('ok')) return;
  b.classList.add('vol'); b.textContent = c.t;
  if (c.nom) b.classList.add('nom');
  abiertas.push([b, c]);
  if (abiertas.length < 2) return;
  intentos++;
  document.getElementById('n').textContent = intentos;
  var a = abiertas[0], z = abiertas[1];
  if (a[1].id === z[1].id) {
    a[0].classList.add('ok'); z[0].classList.add('ok');
    abiertas = []; aciertos++;
    document.getElementById('p').textContent = aciertos;
    if (aciertos === PARES.length) {
      document.getElementById('msg').textContent = '🎉 ¡Lo lograste en ' + intentos + ' intentos!';
      fiesta();
    }
  } else {
    bloqueo = true;
    setTimeout(function () {
      [a, z].forEach(function (x) {
        x[0].classList.remove('vol', 'nom'); x[0].textContent = '❓';
      });
      abiertas = []; bloqueo = false;
    }, 900);
  }
}
iniciar();
"""


def juego_memoria():
    pares = [[d["emoji"], n] for d, n in zip(DERECHOS, NOMBRES_CORTOS)]
    return juego("#FFF3B0", MEMORIA_CSS, MEMORIA_HTML, MEMORIA_JS, {"__PARES__": pares})


# ----- Juego 2: ¿Qué derecho es? -----
QUIZ_CSS = """
  .progreso { height: 14px; background: #fff; border-radius: 999px; overflow: hidden; margin-bottom: 14px; }
  #prog { height: 100%; width: 0; background: linear-gradient(90deg, #FF9EC4, #FFE066, #7ED9B8); transition: width .3s; }
  .pregunta { background: #fff; border-radius: 22px; padding: 14px 18px; font-size: 18px; line-height: 1.5; margin-bottom: 14px; }
  .opciones { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
  .op { font-family: inherit; font-size: 15px; font-weight: 600; color: #4A4063; background: #fff;
        border: 3px solid #E5DBFF; border-radius: 18px; padding: 12px 8px; cursor: pointer; }
  .op:hover { transform: translateY(-2px); border-color: #C3A6FF; }
  .op.bien { background: #CFF5E7; border-color: #7ED9B8; }
  .op.mal { background: #FFD6E8; border-color: #FF9EC4; }
"""
QUIZ_HTML = """
<div class="tablero">
  <div class="barra">
    <span class="pildora">❓ Pregunta <b id="n">1</b> de 7</span>
    <span class="pildora">⭐ <b id="pts">0</b></span>
  </div>
  <div class="progreso"><div id="prog"></div></div>
  <div class="pregunta" id="q"></div>
  <div class="opciones" id="ops"></div>
  <div class="mensaje" id="msg"></div>
  <button class="boton rosa" id="sig" onclick="siguiente()" style="display:none">Siguiente ➡️</button>
</div>
"""
QUIZ_JS = """
var SIT = __SIT__, NOM = __NOM__;   // NOM: [[emoji, nombre], ...]
var orden, idx, pts, bloq;
function iniciar() {
  orden = mezclar(SIT); idx = 0; pts = 0;
  document.getElementById('sig').onclick = siguiente;
  mostrar();
}
function mostrar() {
  bloq = false;
  var s = orden[idx];
  document.getElementById('n').textContent = idx + 1;
  document.getElementById('pts').textContent = pts;
  document.getElementById('prog').style.width = (idx / orden.length * 100) + '%';
  document.getElementById('q').textContent = s[0];
  document.getElementById('msg').textContent = '';
  document.getElementById('sig').style.display = 'none';
  var correcta = NOM.filter(function (x) { return x[1] === s[1]; })[0];
  var otras = mezclar(NOM.filter(function (x) { return x[1] !== s[1]; })).slice(0, 3);
  var ops = document.getElementById('ops');
  ops.innerHTML = '';
  mezclar(otras.concat([correcta])).forEach(function (o) {
    var b = document.createElement('button');
    b.className = 'op'; b.textContent = o[0] + ' ' + o[1];
    b.onclick = function () { elegir(b, o[1]); };
    ops.appendChild(b);
  });
}
function elegir(b, nombre) {
  if (bloq) return;
  bloq = true;
  var s = orden[idx], msg = document.getElementById('msg');
  if (nombre === s[1]) {
    b.classList.add('bien'); pts++;
    msg.textContent = '✅ ¡Correcto! ' + s[2];
  } else {
    b.classList.add('mal');
    msg.textContent = '💡 Era «' + s[1] + '». ' + s[2];
    document.querySelectorAll('.op').forEach(function (x) {
      if (x.textContent.indexOf(s[1]) > -1) x.classList.add('bien');
    });
  }
  document.getElementById('pts').textContent = pts;
  var sig = document.getElementById('sig');
  sig.style.display = 'inline-block';
  sig.textContent = (idx === orden.length - 1) ? '🏁 Ver mi resultado' : 'Siguiente ➡️';
}
function siguiente() {
  idx++;
  if (idx >= orden.length) { final(); } else { mostrar(); }
}
function final() {
  document.getElementById('prog').style.width = '100%';
  var estrellas = pts >= 6 ? '⭐⭐⭐' : (pts >= 4 ? '⭐⭐' : '⭐');
  document.getElementById('q').textContent = estrellas + ' Acertaste ' + pts + ' de ' + orden.length + '. ' +
    (pts >= 5 ? '¡Eres un experto en derechos!' : '¡Buen intento! Mira los videos y vuelve a jugar.');
  document.getElementById('ops').innerHTML = '';
  document.getElementById('msg').textContent = '';
  var sig = document.getElementById('sig');
  sig.style.display = 'inline-block';
  sig.textContent = '🔄 Jugar otra vez';
  sig.onclick = iniciar;
  if (pts >= 5) fiesta();
}
iniciar();
"""


def juego_quiz():
    nombres = [[d["emoji"], n] for d, n in zip(DERECHOS, NOMBRES_CORTOS)]
    return juego("#D4ECFF", QUIZ_CSS, QUIZ_HTML, QUIZ_JS, {"__SIT__": SITUACIONES, "__NOM__": nombres})


# ----- Juego 3: Sopa de letras -----
SOPA_PALABRAS = ["ESCUELA", "JUSTICIA", "DIGNIDAD", "TRABAJO", "RESPETO", "VOTAR", "DERECHOS"]

SOPA_CSS = """
  .sopa { display: grid; grid-template-columns: repeat(10, 1fr); gap: 4px; max-width: 520px; margin: 0 auto 12px; }
  .l { aspect-ratio: 1; font-family: inherit; font-size: clamp(14px, 3.8vw, 24px); font-weight: 600; color: #4A4063;
       background: #fff; border: 3px solid #E5DBFF; border-radius: 12px; cursor: pointer; padding: 0; }
  .l:hover { border-color: #C3A6FF; }
  .l.sel { background: #FFE066; border-color: #F2C94C; }
  .l.h0 { background: #FFD6E8; border-color: #FF9EC4; } .l.h1 { background: #CFF5E7; border-color: #7ED9B8; }
  .l.h2 { background: #D4ECFF; border-color: #9CCBFF; } .l.h3 { background: #E5DBFF; border-color: #C3A6FF; }
  .l.h4 { background: #FFE5CC; border-color: #FFB57A; } .l.h5 { background: #FFF3B0; border-color: #F2C94C; }
  .l.h6 { background: #D8F5B8; border-color: #8FD14F; }
  .lista { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin: 8px 0; }
  .chip { background: #fff; border-radius: 999px; padding: 5px 14px; font-weight: 600; font-size: 14px; }
  .chip.hecha { text-decoration: line-through; opacity: .6; }
"""
SOPA_HTML = """
<div class="tablero">
  <div class="barra"><span class="pildora">🔍 Encontradas: <b id="n">0</b> de 7</span></div>
  <div class="sopa" id="sopa"></div>
  <div class="lista" id="lista"></div>
  <div class="mensaje" id="msg"></div>
  <button class="boton rosa" onclick="nueva()">🔄 Nueva sopa</button>
</div>
"""
SOPA_JS = """
var PALABRAS = __PAL__, N = 10;
var DIRS = [[0, 1], [1, 0], [1, 1]];   // → ↓ ↘
var grid, inicio, encontradas, celdas;

function colocar(g, p) {
  for (var t = 0; t < 200; t++) {
    var d = DIRS[Math.floor(Math.random() * DIRS.length)];
    var r = Math.floor(Math.random() * N), c = Math.floor(Math.random() * N);
    if (r + d[0] * (p.length - 1) >= N || c + d[1] * (p.length - 1) >= N) continue;
    var ok = true, i;
    for (i = 0; i < p.length; i++) {
      var x = g[r + d[0] * i][c + d[1] * i];
      if (x !== '' && x !== p[i]) { ok = false; break; }
    }
    if (!ok) continue;
    for (i = 0; i < p.length; i++) g[r + d[0] * i][c + d[1] * i] = p[i];
    return true;
  }
  return false;
}
function vacia() {
  var g = [];
  for (var r = 0; r < N; r++) { g.push([]); for (var c = 0; c < N; c++) g[r].push(''); }
  return g;
}
function rellenar(g) {
  var L = 'ABCDEFGHIJLMNOPRSTUV';
  for (var r = 0; r < N; r++) for (var c = 0; c < N; c++)
    if (g[r][c] === '') g[r][c] = L[Math.floor(Math.random() * L.length)];
  return g;
}
function generar() {
  var lista = PALABRAS.slice().sort(function (a, b) { return b.length - a.length; });
  for (var k = 0; k < 300; k++) {
    var g = vacia();
    if (lista.every(function (p) { return colocar(g, p); })) return rellenar(g);
  }
  var g2 = vacia();   // plan B: una palabra por fila
  PALABRAS.forEach(function (p, i) { for (var j = 0; j < p.length; j++) g2[i][j] = p[j]; });
  return rellenar(g2);
}
function nueva() {
  grid = generar(); inicio = null; encontradas = []; celdas = [];
  document.getElementById('n').textContent = 0;
  document.getElementById('msg').textContent = '👆 Toca la primera y la última letra de cada palabra';
  var s = document.getElementById('sopa'); s.innerHTML = '';
  for (var r = 0; r < N; r++) {
    celdas.push([]);
    for (var c = 0; c < N; c++) {
      var b = document.createElement('button');
      b.className = 'l'; b.textContent = grid[r][c];
      (function (rr, cc) { b.onclick = function () { toca(rr, cc); }; })(r, c);
      s.appendChild(b); celdas[r].push(b);
    }
  }
  var l = document.getElementById('lista'); l.innerHTML = '';
  PALABRAS.forEach(function (p, i) {
    var chip = document.createElement('span');
    chip.className = 'chip'; chip.id = 'chip' + i; chip.textContent = p;
    l.appendChild(chip);
  });
}
function limpiarSel() {
  for (var r = 0; r < N; r++) for (var c = 0; c < N; c++) celdas[r][c].classList.remove('sel');
}
function toca(r, c) {
  var msg = document.getElementById('msg');
  if (encontradas.length === PALABRAS.length) return;
  if (!inicio) { inicio = [r, c]; celdas[r][c].classList.add('sel'); return; }
  var dr = r - inicio[0], dc = c - inicio[1];
  var alineada = (dr === 0 || dc === 0 || Math.abs(dr) === Math.abs(dc));
  if (!alineada || (dr === 0 && dc === 0)) {      // empieza una selección nueva desde aquí
    limpiarSel();
    if (dr === 0 && dc === 0) { inicio = null; return; }
    inicio = [r, c]; celdas[r][c].classList.add('sel'); return;
  }
  var largo = Math.max(Math.abs(dr), Math.abs(dc)) + 1;
  var sr = dr === 0 ? 0 : (dr > 0 ? 1 : -1), sc = dc === 0 ? 0 : (dc > 0 ? 1 : -1);
  var cs = [], texto = '';
  for (var i = 0; i < largo; i++) {
    var rr = inicio[0] + sr * i, cc = inicio[1] + sc * i;
    cs.push([rr, cc]); texto += grid[rr][cc];
  }
  var rev = texto.split('').reverse().join('');
  var idx = -1;
  PALABRAS.forEach(function (p, k) { if (p === texto || p === rev) idx = k; });
  limpiarSel(); inicio = null;
  if (idx < 0) { msg.textContent = '🤔 Esa no está en la lista. ¡Sigue buscando!'; return; }
  if (encontradas.indexOf(idx) > -1) { msg.textContent = '✅ Esa ya la encontraste.'; return; }
  encontradas.push(idx);
  cs.forEach(function (x) { celdas[x[0]][x[1]].classList.add('h' + (idx % 7)); });
  document.getElementById('chip' + idx).classList.add('hecha');
  document.getElementById('chip' + idx).textContent = '✅ ' + PALABRAS[idx];
  document.getElementById('n').textContent = encontradas.length;
  if (encontradas.length === PALABRAS.length) {
    msg.textContent = '🎉 ¡Las encontraste todas!'; fiesta();
  } else {
    msg.textContent = '⭐ ¡Muy bien! Encontraste ' + PALABRAS[idx];
  }
}
nueva();
"""


def juego_sopa():
    return juego("#CFF5E7", SOPA_CSS, SOPA_HTML, SOPA_JS, {"__PAL__": SOPA_PALABRAS})


# ----- Juego 4: Crucigrama -----
# d = 0 horizontal, 1 vertical; (f, c) = fila y columna donde empieza la palabra
CRUCIGRAMA = [
    {"p": "IGUALDAD", "f": 0, "c": 0, "d": 1, "pista": "Cuando todas las personas valen lo mismo y tienen las mismas oportunidades."},
    {"p": "TRABAJO", "f": 1, "c": 2, "d": 0, "pista": "Lo que hacen las personas para ganarse la vida, con una paga justa."},
    {"p": "RESPETO", "f": 1, "c": 3, "d": 1, "pista": "Tratar bien a los demás, aunque piensen distinto a ti."},
    {"p": "ESCUELA", "f": 3, "c": 2, "d": 0, "pista": "Lugar donde aprendes a leer, escribir y descubrir cosas nuevas."},
    {"p": "DERECHOS", "f": 5, "c": 0, "d": 0, "pista": "Cosas que todas las personas podemos tener, hacer y exigir."},
    {"p": "COMUNIDAD", "f": 7, "c": 2, "d": 0, "pista": "Grupo de personas que viven juntas en un mismo barrio o pueblo."},
    {"p": "VOTAR", "f": 0, "c": 8, "d": 1, "pista": "Elegir con tu opinión a quienes nos representan."},
    {"p": "DIGNIDAD", "f": 0, "c": 10, "d": 1, "pista": "Valor que tiene toda persona, solo por ser persona."},
]

CRUCI_CSS = """
  .pistaact { background: #fff; border-radius: 20px; padding: 10px 14px; font-size: 15px; line-height: 1.4;
              margin-bottom: 14px; min-height: 58px; display: flex; align-items: center; justify-content: center; }
  .cruci { display: grid; gap: 3px; margin: 0 auto 8px; }
  .cel { position: relative; aspect-ratio: 1; }
  .cel input { width: 100%; height: 100%; text-align: center; font-family: inherit; font-size: clamp(14px, 4vw, 22px);
               font-weight: 600; color: #4A4063; background: #fff; border: 3px solid #E5DBFF; border-radius: 10px;
               padding: 6px 0 0; text-transform: uppercase; outline: none; }
  .cel.act input { background: #FFF3B0; border-color: #F2C94C; }
  .cel.cur input { background: #FFE066; border-color: #E8A317; }
  .cel input.bien { background: #CFF5E7; border-color: #7ED9B8; }
  .cel input.mal { background: #FFD6E8; border-color: #FF9EC4; }
  .cel input.pista { color: #8E5CFF; }
  .cel .n { position: absolute; top: 2px; left: 5px; font-size: 11px; font-weight: 600; pointer-events: none; }
  .fila { display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; }
  .dosc { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; text-align: left; margin-top: 16px; }
  .dosc h4 { font-family: 'Open Sans', Arial, Helvetica, sans-serif; font-size: 17px; font-weight: 700; margin-bottom: 6px; }
  .it { background: #fff; border-radius: 14px; padding: 7px 10px; margin-bottom: 6px; font-size: 13px;
        line-height: 1.3; cursor: pointer; }
  .it:hover { background: #FFF3B0; }
"""
CRUCI_HTML = """
<div class="tablero">
  <div class="pistaact" id="pista">👆 Toca una casilla para empezar</div>
  <div class="cruci" id="cruci"></div>
  <div class="fila">
    <button class="boton" onclick="revisar()">✅ Revisar</button>
    <button class="boton" onclick="darPista()">💡 Pista</button>
    <button class="boton rosa" onclick="borrar()">🧹 Borrar todo</button>
  </div>
  <div class="mensaje" id="msg"></div>
  <div class="dosc">
    <div><h4>→ Horizontales</h4><div id="hor"></div></div>
    <div><h4>↓ Verticales</h4><div id="ver"></div></div>
  </div>
</div>
"""
CRUCI_JS = """
var ENT = __ENT__;   // d: 0 horizontal, 1 vertical
var H = 0, W = 0, SOL = {}, INP = {}, PAL = {}, cursor = null, actual = null, dir = 0, ganado = false;

function clave(r, c) { return r + ',' + c; }
function celdasDe(e) {
  var out = [];
  for (var i = 0; i < e.p.length; i++) out.push([e.f + (e.d ? i : 0), e.c + (e.d ? 0 : i)]);
  return out;
}
function construir() {
  ENT.forEach(function (e) {
    celdasDe(e).forEach(function (rc, i) {
      var k = clave(rc[0], rc[1]);
      SOL[k] = e.p[i];
      PAL[k] = PAL[k] || {};
      PAL[k][e.d] = e;
      H = Math.max(H, rc[0] + 1); W = Math.max(W, rc[1] + 1);
    });
  });
  var inicios = [];
  ENT.forEach(function (e) { var k = clave(e.f, e.c); if (inicios.indexOf(k) < 0) inicios.push(k); });
  inicios.sort(function (a, b) {
    var x = a.split(',').map(Number), y = b.split(',').map(Number);
    return (x[0] - y[0]) || (x[1] - y[1]);
  });
  ENT.forEach(function (e) { e.n = inicios.indexOf(clave(e.f, e.c)) + 1; });

  var g = document.getElementById('cruci');
  g.style.gridTemplateColumns = 'repeat(' + W + ', minmax(0, 1fr))';
  g.style.maxWidth = (W * 48) + 'px';
  for (var r = 0; r < H; r++) {
    for (var c = 0; c < W; c++) {
      var k = clave(r, c), d = document.createElement('div');
      if (SOL[k]) {
        d.className = 'cel';
        var inp = document.createElement('input');
        inp.maxLength = 1; inp.autocomplete = 'off';
        INP[k] = inp;
        enlazar(inp, r, c);
        d.appendChild(inp);
        var ni = inicios.indexOf(k);
        if (ni > -1) {
          var n = document.createElement('span');
          n.className = 'n'; n.textContent = ni + 1;
          d.appendChild(n);
        }
      }
      g.appendChild(d);
    }
  }
  [0, 1].forEach(function (dd) {
    var cont = document.getElementById(dd ? 'ver' : 'hor');
    ENT.filter(function (e) { return e.d === dd; }).sort(function (a, b) { return a.n - b.n; }).forEach(function (e) {
      var it = document.createElement('div');
      it.className = 'it'; it.textContent = e.n + '. ' + e.pista;
      it.onclick = function () { dir = e.d; elegir(clave(e.f, e.c), false); };
      cont.appendChild(it);
    });
  });
  var primera = ENT.slice().sort(function (a, b) { return a.n - b.n; })[0];
  dir = primera.d; actual = primera; cursor = clave(primera.f, primera.c);
  resaltar();
}
function enlazar(inp, r, c) {
  var k = clave(r, c);
  inp.addEventListener('mousedown', function () { elegir(k, k === cursor); });
  inp.addEventListener('focus', function () { if (cursor !== k) elegir(k, false); });
  inp.addEventListener('input', function () {
    inp.value = inp.value.toUpperCase().replace(/[^A-ZÑ]/g, '').slice(-1);
    inp.className = '';
    if (inp.value) avanzar(k, 1);
    comprobarFin();
  });
  inp.addEventListener('keydown', function (ev) {
    if (ev.key === 'Backspace' && !inp.value) { avanzar(k, -1); ev.preventDefault(); }
    else if (ev.key === 'ArrowRight') mover(r, c, 0, 1);
    else if (ev.key === 'ArrowLeft') mover(r, c, 0, -1);
    else if (ev.key === 'ArrowDown') mover(r, c, 1, 0);
    else if (ev.key === 'ArrowUp') mover(r, c, -1, 0);
  });
}
function elegir(k, cambiar) {
  var p = PAL[k], otra = dir ? 0 : 1;
  if (cambiar && p[otra]) dir = otra;
  else if (!p[dir]) dir = p[0] ? 0 : 1;
  actual = p[dir]; cursor = k;
  resaltar();
  INP[k].focus();
}
function resaltar() {
  Object.keys(INP).forEach(function (k) { INP[k].parentNode.classList.remove('act', 'cur'); });
  celdasDe(actual).forEach(function (rc) { INP[clave(rc[0], rc[1])].parentNode.classList.add('act'); });
  INP[cursor].parentNode.classList.add('cur');
  document.getElementById('pista').textContent = actual.n + (actual.d ? ' ↓  ' : ' →  ') + actual.pista;
}
function avanzar(k, paso) {
  var cs = celdasDe(actual), i = 0;
  while (i < cs.length && clave(cs[i][0], cs[i][1]) !== k) i++;
  var j = i + paso;
  if (j < 0 || j >= cs.length) return;
  var nk = clave(cs[j][0], cs[j][1]);
  cursor = nk; resaltar(); INP[nk].focus();
  if (paso < 0) { INP[nk].value = ''; INP[nk].className = ''; }
}
function mover(r, c, dr, dc) {
  var rr = r + dr, cc = c + dc;
  while (rr >= 0 && rr < H && cc >= 0 && cc < W) {
    var nk = clave(rr, cc);
    if (INP[nk]) { dir = dr !== 0 ? 1 : 0; elegir(nk, false); return; }
    rr += dr; cc += dc;
  }
}
function revisar() {
  var bien = 0, total = 0;
  Object.keys(INP).forEach(function (k) {
    total++;
    var v = INP[k].value;
    if (!v) { INP[k].className = ''; return; }
    if (v === SOL[k]) { INP[k].className = 'bien'; bien++; } else { INP[k].className = 'mal'; }
  });
  var msg = document.getElementById('msg');
  if (bien === total) {
    msg.textContent = '🎉 ¡Completaste el crucigrama!';
    if (!ganado) { ganado = true; fiesta(); }
  } else {
    msg.textContent = '🔎 Tienes ' + bien + ' de ' + total + ' letras bien. Las rosadas necesitan otra mirada.';
  }
}
function comprobarFin() {
  var ok = Object.keys(INP).every(function (k) { return INP[k].value === SOL[k]; });
  if (ok) revisar();
}
function darPista() {
  var cs = celdasDe(actual), msg = document.getElementById('msg');
  for (var i = 0; i < cs.length; i++) {
    var k = clave(cs[i][0], cs[i][1]);
    if (INP[k].value !== SOL[k]) {
      INP[k].value = SOL[k]; INP[k].className = 'pista';
      msg.textContent = '💡 Te regalé una letra.';
      comprobarFin();
      return;
    }
  }
  msg.textContent = '✅ Esta palabra ya está completa.';
}
function borrar() {
  Object.keys(INP).forEach(function (k) { INP[k].value = ''; INP[k].className = ''; });
  ganado = false;
  document.getElementById('msg').textContent = '';
}
construir();
"""


def juego_crucigrama():
    return juego("#FFE5CC", CRUCI_CSS, CRUCI_HTML, CRUCI_JS, {"__ENT__": CRUCIGRAMA})


# ---------- Páginas ----------
def contenedor(clave):
    """Contenedor con nombre (sirve para decorar sus botones con CSS)."""
    try:
        return st.container(key=clave)
    except TypeError:  # versiones antiguas de Streamlit sin key=
        return st.container()


def pagina_inicio():
    st.markdown(
        f'<div class="banner"><img src="data:image/jpeg;base64,{BANNER_B64}" '
        'alt="Derechos. Son tuyos, defiéndelos."></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="intro" id="derechos">
          <div class="intro-titulo">‘Derechos. Son tuyos. Defiéndelos.’</div>
          <p>Es una serie de 7 videos y materiales educativos que enseñan sobre algunos derechos humanos
             y los derechos que tenemos según la Constitución de Puerto Rico.</p>
          <p>No podemos defender nuestros derechos si no los conocemos. Por eso, queremos ayudar a que todas
             las personas de Puerto Rico conozcan sus derechos y los de sus comunidades. Así podrán
             protegerlos y asegurarse de que se respeten.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    # Las tarjetas van centradas en una columna central
    _, centro, _ = st.columns([1, 2.4, 1])
    for i, d in enumerate(DERECHOS):
        with centro:
            components.html(flashcard(d, i), height=ALTO_CARTA + 40)


def banner_pagina(emoji, titulo, subtitulo):
    st.markdown(
        f"""
        <div class="juegos-banner">
          <div><span class="flota">{emoji}</span><span class="flota">📚</span><span class="flota">🎒</span><span class="flota">🎓</span><span class="flota">🖍️</span></div>
          <div class="juegos-titulo">{titulo}</div>
          <p>{subtitulo}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pagina_juegos():
    """Menú de juegos: solo botones decorados que llevan a la página de cada juego."""
    banner_pagina("🏫", "¡Juega y aprende!", "Elige un juego, diviértete y descubre cuánto sabes sobre tus derechos.")
    _, centro, _ = st.columns([1, 3, 1])
    with centro:
        fila1 = st.columns(2, gap="large")
        fila2 = st.columns(2, gap="large")
        for i, (pagina, etiqueta) in enumerate(JUEGOS_MENU):
            with (fila1 + fila2)[i]:
                with contenedor(f"juego_{i}"):
                    try:
                        st.page_link(pagina, label=etiqueta, width="stretch")
                    except TypeError:  # versiones de Streamlit sin el parámetro width
                        st.page_link(pagina, label=etiqueta)


def pagina_de_juego(instrucciones, contenido, alto):
    """Cuerpo común de cada página de juego: botón de volver, instrucciones y el juego."""
    _, centro, _ = st.columns([1, 2.4, 1])
    with centro:
        with contenedor("volver"):
            st.page_link(juegos, label="⬅️ Volver a los juegos")
        st.markdown(f'<div class="como">{instrucciones}</div>', unsafe_allow_html=True)
        components.html(contenido, height=alto)


def pagina_memoria():
    banner_pagina("🧠", "Memoria de derechos", "Encuentra las parejas.")
    pagina_de_juego("<b>Cómo se juega:</b> toca las tarjetas y encuentra las parejas: "
                    "cada dibujo va con el nombre de su derecho.", juego_memoria(), 720)


def pagina_preguntas():
    banner_pagina("📝", "¿Qué derecho es?", "Lee la situación y descubre el derecho.")
    pagina_de_juego("<b>Cómo se juega:</b> lee la situación y elige qué derecho se está cumpliendo.",
                    juego_quiz(), 680)


def pagina_sopa():
    banner_pagina("🔍", "Sopa de letras", "Encuentra las palabras escondidas.")
    pagina_de_juego("<b>Cómo se juega:</b> las palabras están escondidas en horizontal, vertical o en diagonal "
                    "(y también al revés). Toca la primera letra y luego la última.", juego_sopa(), 900)


def pagina_crucigrama():
    banner_pagina("✏️", "Crucigrama", "Completa las palabras con las pistas.")
    pagina_de_juego("<b>Cómo se juega:</b> toca una casilla, lee la pista y escribe la palabra. "
                    "Si te atascas, usa el botón de pista. Toca otra vez la misma casilla para cambiar de dirección.",
                    juego_crucigrama(), 1040)


def pagina_material():
    """Material para educadores: los dos botones de cada derecho (PDF y formato libro B/N)."""
    banner_pagina("📘", "Material para educadores", "Descarga el material de cada derecho para usarlo en clase.")
    _, centro, _ = st.columns([1, 2.4, 1])
    for i, d in enumerate(DERECHOS):
        with centro:
            st.markdown(
                f'<div class="mat-titulo" style="background:{COLORES_CARTA[i % len(COLORES_CARTA)]}">'
                f'{d["emoji"]} {html.escape(d["titulo"])}</div>',
                unsafe_allow_html=True,
            )
            b1, b2 = st.columns(2)
            b1.link_button("📘 Para material educativo pulsa aquí", f"{BASE}/wp-content/uploads/{d['pdf']}",
                           type="primary", use_container_width=True)
            b2.link_button("🖍️ Formato libro B/N", f"{BASE}/wp-content/uploads/{d['bn']}",
                           use_container_width=True)


# ---------- Navegación entre páginas ----------
inicio = st.Page(pagina_inicio, title="Inicio", icon="🏠", default=True)
juegos = st.Page(pagina_juegos, title="Juegos", icon="🎮", url_path="juegos")
memoria = st.Page(pagina_memoria, title="Memoria", icon="🧠", url_path="memoria")
preguntas = st.Page(pagina_preguntas, title="¿Qué derecho es?", icon="📝", url_path="que-derecho-es")
sopa = st.Page(pagina_sopa, title="Sopa de letras", icon="🔍", url_path="sopa-de-letras")
crucigrama = st.Page(pagina_crucigrama, title="Crucigrama", icon="✏️", url_path="crucigrama")
material = st.Page(pagina_material, title="Material para educadores", icon="📘", url_path="material-educadores")

# Botones del menú de juegos (en este orden): (página, texto del botón)
JUEGOS_MENU = [
    (memoria, "🧠  Memoria"),
    (preguntas, "📝  ¿Qué derecho es?"),
    (sopa, "🔍  Sopa de letras"),
    (crucigrama, "✏️  Crucigrama"),
]

try:
    navegacion = st.navigation([inicio, juegos, material, memoria, preguntas, sopa, crucigrama], position="hidden")
except TypeError:  # versiones antiguas de Streamlit que no tienen position="hidden"
    navegacion = st.navigation([inicio, juegos, material, memoria, preguntas, sopa, crucigrama])

# ---------- Encabezado (se muestra en TODAS las páginas) ----------
# Orden: logo, Herramientas, YouTube, Quiénes somos, Contáctanos
st.header("", anchor="inicio", divider=False)

cabecera = st.columns([2.4, 1.2, 1.2, 1.4, 1.3], vertical_alignment="center")
cabecera[0].image(base64.b64decode(LOGO_B64), width=320)
with cabecera[1].popover("🧰 Herramientas", use_container_width=True):
    st.page_link(inicio, label="Derechos", icon="⚖️")
    st.page_link(juegos, label="Juegos", icon="🎮")
    st.page_link(material, label="Material para educadores", icon="📘")
cabecera[2].link_button("▶️ YouTube", YOUTUBE, use_container_width=True)
with cabecera[3].popover("👋 Quiénes somos", use_container_width=True):
    for texto, url in QUIENES_SOMOS:
        st.markdown(f"[{texto}]({url})")
cabecera[4].link_button("💌 Contáctanos", f"{BASE}/contactanos", use_container_width=True)

# ---------- Contenido de la página elegida ----------
navegacion.run()

# ---------- Pie de página: solo el recuadro de redes sociales ----------
redes = " ".join(f'<a href="{u}" target="_blank">{n}</a>' for n, u in SOCIALES)
st.markdown(
    f'<div class="pie"><p>Síguenos en: {redes}</p></div>',
    unsafe_allow_html=True,
)

# ---------- Volver arriba ----------
st.markdown('<a class="arriba" href="#inicio" title="Volver arriba">⬆️</a>', unsafe_allow_html=True)
