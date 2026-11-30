import streamlit as st

"""
Homepage similar a "Derecho a tener derechos" (Espacios Abiertos).

Instalar y ejecutar:
    pip install flask
    python app.py
    -> abrir http://127.0.0.1:5000

Botones incluidos (igual que la página original):
  - Redes sociales (Facebook, Twitter, YouTube, Instagram)
  - Contáctanos y ¡Apóyanos!
  - Menú con submenús (Herramientas, Quiénes somos, Prensa)
  - "Ver más / Ver menos" en cada derecho
  - "Para material educativo pulsa aquí" y "Formato libro B/N" (PDF)
  - Suscríbete (formulario de correo)
  - Volver arriba
"""
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

BASE = "https://espaciosabiertos.org"

SOCIALES = [
    ("Facebook", "https://www.facebook.com/espaciosabiertos"),
    ("Twitter", "https://twitter.com/EApuertorico"),
    ("YouTube", "https://www.youtube.com/channel/UCQ5LcPlbtv0khuKXO-u2a6w/videos"),
    ("Instagram", "https://www.instagram.com/espaciosabiertospr/"),
]

# Menú: (texto, enlace, submenú opcional)
MENU = [
    ("Publicaciones", f"{BASE}/publicaciones/", []),
    ("Herramientas", f"{BASE}/herramientas-2/", [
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
    ("Quiénes somos", f"{BASE}/sobre-nosotros/", [
        ("Misión", f"{BASE}/sobre-nosotros/#mision"),
    ]),
    ("Blog", f"{BASE}/blog/", []),
    ("Prensa", "#", [
        ("EA en los medios", f"{BASE}/ea-en-los-medios/"),
        ("Comunicados de prensa", f"{BASE}/comunicados-de-prensa/"),
        ("Contacto de prensa", f"{BASE}/contacto-de-prensa-2/"),
    ]),
]

# Cada derecho: título, resumen (visible), detalle (se muestra con "Ver más"),
# id del video de YouTube y nombres de los PDF.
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

SUSCRITOS = []  # En producción, guarda esto en una base de datos.

PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Serie de 7 videos sobre derechos humanos y constitucionales.">
<title>Derecho a tener derechos</title>
<style>
  :root { --azul:#1d3b6f; --acento:#e8a317; --texto:#222; --fondo:#fff; --gris:#f3f4f7; }
  * { box-sizing: border-box; }
  body { margin:0; font-family: Georgia, 'Times New Roman', serif; color:var(--texto); background:var(--fondo); line-height:1.6; }
  a { color:var(--azul); }
  .barra { background:var(--azul); display:flex; justify-content:space-between; align-items:center; padding:6px 24px; flex-wrap:wrap; gap:8px; }
  .barra a { color:#fff; text-decoration:none; font:14px Arial, sans-serif; margin-right:14px; }
  .btn { display:inline-block; padding:10px 20px; border:2px solid var(--azul); border-radius:6px; background:var(--azul);
         color:#fff; font:bold 15px Arial, sans-serif; text-decoration:none; cursor:pointer; }
  .btn:hover { background:#14284d; }
  .btn.acento { background:var(--acento); border-color:var(--acento); color:#111; }
  .btn.acento:hover { background:#c98d10; }
  .btn.claro { background:#fff; color:var(--azul); }
  .btn.claro:hover { background:var(--gris); }
  .btn.mini { padding:6px 12px; font-size:13px; }
  header.nav { display:flex; justify-content:space-between; align-items:center; padding:14px 24px; flex-wrap:wrap; gap:12px; border-bottom:1px solid #ddd; }
  .logo { font:bold 24px Arial, sans-serif; color:var(--azul); text-decoration:none; }
  nav ul { list-style:none; display:flex; gap:20px; margin:0; padding:0; flex-wrap:wrap; }
  nav li { position:relative; }
  nav a { text-decoration:none; font:15px Arial, sans-serif; color:var(--texto); }
  nav li ul { display:none; position:absolute; top:100%; left:0; background:#fff; border:1px solid #ddd; padding:10px 14px; min-width:210px; flex-direction:column; gap:8px; z-index:10; }
  nav li:hover > ul, nav li:focus-within > ul { display:flex; }
  .hero { background:linear-gradient(135deg, var(--azul), #3b6bb5); color:#fff; text-align:center; padding:64px 24px; }
  .hero h1 { margin:0 0 12px; font-size:clamp(28px, 5vw, 46px); }
  .hero p { max-width:760px; margin:8px auto; font-size:18px; }
  .hero .premio { margin-top:20px; }
  main { max-width:960px; margin:0 auto; padding:32px 20px; }
  .derecho { display:grid; grid-template-columns:1fr 1fr; gap:28px; align-items:start; padding:32px 0; border-bottom:1px solid #e3e3e3; }
  .derecho h2 { margin-top:0; color:var(--azul); font-size:24px; }
  .video { position:relative; padding-top:56.25%; background:#000; border-radius:8px; overflow:hidden; }
  .video iframe { position:absolute; inset:0; width:100%; height:100%; border:0; }
  .detalle { display:none; }
  .detalle.abierto { display:block; }
  .acciones { display:flex; flex-wrap:wrap; gap:10px; margin-top:14px; }
  .suscribe { background:var(--gris); padding:40px 20px; text-align:center; }
  .suscribe form { max-width:420px; margin:16px auto 0; display:flex; flex-direction:column; gap:10px; text-align:left; }
  .suscribe label { font:14px Arial, sans-serif; }
  .suscribe input { padding:10px; font-size:16px; border:1px solid #bbb; border-radius:6px; }
  #mensaje { font:14px Arial, sans-serif; min-height:20px; }
  footer { background:var(--azul); color:#fff; padding:36px 24px; text-align:center; }
  footer a { color:#fff; margin:0 8px; font:14px Arial, sans-serif; }
  footer .btn { margin:14px 0; }
  #arriba { position:fixed; right:20px; bottom:20px; display:none; width:44px; height:44px; border-radius:50%;
            border:0; background:var(--acento); font-size:20px; cursor:pointer; }
  @media (max-width: 720px) { .derecho { grid-template-columns:1fr; } }
</style>
</head>
<body>

<div class="barra">
  <div>
    {% for nombre, url in sociales %}<a href="{{ url }}" target="_blank" rel="noopener">{{ nombre }}</a>{% endfor %}
  </div>
  <a class="btn mini claro" href="{{ base }}/contactanos">Contáctanos</a>
</div>

<header class="nav">
  <a class="logo" href="/">Espacios Abiertos</a>
  <nav>
    <ul>
      {% for texto, url, sub in menu %}
      <li>
        <a href="{{ url }}">{{ texto }}</a>
        {% if sub %}
        <ul>{% for t, u in sub %}<li><a href="{{ u }}">{{ t }}</a></li>{% endfor %}</ul>
        {% endif %}
      </li>
      {% endfor %}
    </ul>
  </nav>
  <a class="btn acento" href="{{ base }}/apoyanos/">¡Apóyanos!</a>
</header>

<section class="hero">
  <h1>Derechos. Son tuyos. Defiéndelos.</h1>
  <p>Una serie de 7 videos y materiales complementarios para conocer algunos derechos humanos
     universales y derechos constitucionales de Puerto Rico.</p>
  <p>No se puede defender lo que no se conoce.</p>
  <div class="premio"><a class="btn acento" href="#derechos">Ver la serie</a></div>
</section>

<main id="derechos">
  {% for d in derechos %}
  <article class="derecho">
    <div>
      <h2>{{ d.titulo }}</h2>
      <p>{{ d.resumen }}</p>
      <div class="detalle" id="detalle-{{ loop.index }}"><p>{{ d.detalle }}</p></div>
      <div class="acciones">
        <button class="btn mini claro ver-mas" data-target="detalle-{{ loop.index }}" aria-expanded="false">Ver más</button>
        <a class="btn mini" href="{{ base }}/wp-content/uploads/{{ d.pdf }}" target="_blank" rel="noopener">Para material educativo pulsa aquí</a>
        <a class="btn mini claro" href="{{ base }}/wp-content/uploads/{{ d.bn }}" target="_blank" rel="noopener">Formato libro B/N</a>
      </div>
    </div>
    <div class="video">
      <iframe src="https://www.youtube.com/embed/{{ d.video }}" title="{{ d.titulo }}" loading="lazy" allowfullscreen></iframe>
    </div>
  </article>
  {% endfor %}
</main>

<section class="suscribe">
  <h2>Suscríbete</h2>
  <p>Recibe nuestras notificaciones</p>
  <form id="form-suscribir">
    <label for="correo">Correo electrónico * (requerido)</label>
    <input id="correo" name="correo" type="email" required placeholder="tucorreo@ejemplo.com">
    <button class="btn" type="submit">Suscribirme</button>
    <div id="mensaje" role="status"></div>
  </form>
</section>

<footer>
  <h3>¿Qué es EA?</h3>
  <p>Promovemos la transparencia y la rendición de cuentas en los haberes públicos porque creemos
     que una sociedad más abierta será también más justa y equitativa.</p>
  <a class="btn acento" href="{{ base }}/apoyanos/">¡Apóyanos!</a>
  <p>Síguenos en:
    {% for nombre, url in sociales %}<a href="{{ url }}" target="_blank" rel="noopener">{{ nombre }}</a>{% endfor %}
  </p>
  <p>
    <a href="{{ base }}/contactanos-2/">Contáctanos</a>
    <a href="{{ base }}/sitemap/">Sitemap</a>
    <a href="{{ base }}/politica-de-privacidad/">Política de privacidad</a>
  </p>
  <p>&copy; {{ anio }} Espacios Abiertos.</p>
</footer>

<button id="arriba" title="Volver arriba" aria-label="Volver arriba">&uarr;</button>

<script>
  // Botones "Ver más / Ver menos"
  document.querySelectorAll('.ver-mas').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var panel = document.getElementById(btn.dataset.target);
      var abierto = panel.classList.toggle('abierto');
      btn.textContent = abierto ? 'Ver menos' : 'Ver más';
      btn.setAttribute('aria-expanded', abierto);
    });
  });

  // Botón "Volver arriba"
  var arriba = document.getElementById('arriba');
  window.addEventListener('scroll', function () {
    arriba.style.display = window.scrollY > 400 ? 'block' : 'none';
  });
  arriba.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  // Formulario de suscripción
  document.getElementById('form-suscribir').addEventListener('submit', function (e) {
    e.preventDefault();
    var msg = document.getElementById('mensaje');
    fetch('/suscribir', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ correo: document.getElementById('correo').value })
    })
      .then(function (r) { return r.json(); })
      .then(function (data) { msg.textContent = data.mensaje; })
      .catch(function () { msg.textContent = 'Ocurrió un error. Intenta de nuevo.'; });
  });
</script>
</body>
</html>
"""


@app.route("/")
def inicio():
    from datetime import date
    return render_template_string(
        PLANTILLA,
        base=BASE,
        sociales=SOCIALES,
        menu=MENU,
        derechos=DERECHOS,
        anio=date.today().year,
    )


@app.route("/suscribir", methods=["POST"])
def suscribir():
    correo = ((request.get_json(silent=True) or {}).get("correo") or "").strip().lower()
    if "@" not in correo or "." not in correo.split("@")[-1]:
        return jsonify(mensaje="Escribe un correo válido."), 400
    if correo not in SUSCRITOS:
        SUSCRITOS.append(correo)
    return jsonify(mensaje="¡Gracias por suscribirte!")


if __name__ == "__main__":
    app.run(debug=True)
