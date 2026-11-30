import streamlit as st


"""
Analiza la estructura de una página web (HTML, meta tags, enlaces, recursos).

Uso:
    pip install requests beautifulsoup4
    python analizar_pagina.py
    python analizar_pagina.py https://otra-pagina.com
"""
import re
import sys
from collections import Counter
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

URL = sys.argv[1] if len(sys.argv) > 1 else "https://espaciosabiertos.org/derecho-a-tener-derechos-2/"


def descargar(url):
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0 (analisis-html)"}, timeout=20)
    r.raise_for_status()
    return r.text


def main():
    html = descargar(URL)
    soup = BeautifulSoup(html, "html.parser")
    dominio = urlparse(URL).netloc

    print(f"== {URL} ({len(html):,} caracteres de HTML)\n")

    # 1. Metadatos
    print("-- METADATOS --")
    print("title:", soup.title.string.strip() if soup.title else None)
    canon = soup.find("link", rel="canonical")
    print("canonical:", canon["href"] if canon else None)
    for m in soup.find_all("meta"):
        clave = m.get("name") or m.get("property")
        if clave and m.get("content"):
            print(f"meta {clave}: {m['content'][:100]}")

    # 2. Tecnologías detectadas
    print("\n-- TECNOLOGIAS --")
    señales = {
        "WordPress": r"wp-content|wp-includes|wp-json",
        "Slider Revolution": r"revslider|rs-plugin|Slider Revolution",
        "jQuery": r"jquery",
        "Elementor": r"elementor",
        "Google Analytics/Tag Manager": r"googletagmanager|google-analytics|gtag\(",
        "Mailchimp": r"mailchimp|list-manage",
    }
    for nombre, patron in señales.items():
        if re.search(patron, html, re.I):
            print("detectado:", nombre)

    # 3. Encabezados
    print("\n-- ENCABEZADOS --")
    encabezados = [(h.name, h.get_text(" ", strip=True)) for h in soup.find_all(re.compile(r"^h[1-6]$"))]
    for nivel, texto in encabezados:
        print(f"{nivel}: {texto[:90]}")
    repetidos = [t for t, n in Counter(t for _, t in encabezados).items() if n > 1]
    if repetidos:
        print(f"\nEncabezados repetidos ({len(repetidos)}): posible contenido duplicado en el DOM")
        for t in repetidos:
            print("  -", t[:80])

    # 4. Enlaces
    print("\n-- ENLACES --")
    internos, externos, pdfs = set(), set(), set()
    for a in soup.find_all("a", href=True):
        href = urljoin(URL, a["href"])
        if href.lower().endswith(".pdf"):
            pdfs.add(href)
        elif urlparse(href).netloc == dominio:
            internos.add(href)
        elif href.startswith("http"):
            externos.add(href)
    print(f"internos: {len(internos)} | externos: {len(externos)} | PDFs: {len(pdfs)}")
    for p in sorted(pdfs):
        print("  PDF:", p)

    # 5. Iframes / videos
    print("\n-- IFRAMES / VIDEOS --")
    vistos = []
    for f in soup.find_all("iframe"):
        src = f.get("src") or f.get("data-src") or ""
        if src and src not in vistos:
            vistos.append(src)
    for s in vistos:
        print(" ", s)

    # 6. Recursos
    print("\n-- RECURSOS --")
    scripts = [s["src"] for s in soup.find_all("script", src=True)]
    estilos = [l["href"] for l in soup.find_all("link", rel="stylesheet")]
    print(f"scripts externos: {len(scripts)} | inline: {len(soup.find_all('script', src=False))}")
    print(f"hojas de estilo: {len(estilos)}")
    imgs = soup.find_all("img")
    sin_alt = [i for i in imgs if not (i.get("alt") or "").strip()]
    print(f"imagenes: {len(imgs)} | sin texto alt: {len(sin_alt)}")

    # 7. Accesibilidad y SEO basicos
    print("\n-- CHEQUEOS BASICOS --")
    print("atributo lang en <html>:", soup.html.get("lang") if soup.html else None)
    print("h1 presentes:", len(soup.find_all("h1")))
    print("meta description:", bool(soup.find("meta", attrs={"name": "description"})))


if __name__ == "__main__":
    main()
