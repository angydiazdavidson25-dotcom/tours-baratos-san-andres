# Genera la sección de blog de touresbaratos.com (español e inglés).
# Uso, desde la raíz del repositorio: python3 tools/blog/generar-blog.py .
import json, os, sys, html

REPO = sys.argv[1]
SITE = "https://touresbaratos.com"
PUB = "2026-12-30"
WA318 = "https://wa.me/573184098381"
WA322 = "https://wa.me/573222123751"

def esc(s): return html.escape(s, quote=True)

def write(path, text):
    full = os.path.join(REPO, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(text)

FONTS = ('<link rel="icon" href="/img/icono.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..800&display=swap">'
         '<link rel="stylesheet" href="/estilo.css"><link rel="stylesheet" href="/blog/blog.css">')

NAV_ES = ('<nav class="m" aria-label="Principal"><a href="/"><img decoding="async" srcset="/m/img/logo-barra-g.webp 420w" sizes="170px" src="/img/logo-barra.webp" alt="Touresbaratos.com, Nissi VIP Travel and Tours"></a>'
          '<a href="/san-andres/">San Andrés</a><a href="/cartagena/">Cartagena</a><a href="/cartagena/club-nissi-beach-islas-del-rosario/">Club Nissi Beach</a><a href="/blog/">Blog</a>'
          '<button class="btn" type="button" data-reserva="">Reserva ya</button></nav>')
NAV_EN = ('<nav class="m" aria-label="Main"><a href="/en/blog/"><img decoding="async" srcset="/m/img/logo-barra-g.webp 420w" sizes="170px" src="/img/logo-barra.webp" alt="Touresbaratos.com, Nissi VIP Travel and Tours"></a>'
          '<a href="/san-andres/" hreflang="es">San Andrés tours</a><a href="/en/blog/">Travel blog</a><a href="/blog/" hreflang="es">Español</a>'
          f'<a class="btn" href="{WA318}?text=' + "Hi%2C%20I%27d%20like%20to%20book%20a%20tour%20in%20San%20Andr%C3%A9s" + '">Book now</a></nav>')

LEG = '<p class="leg">Rechazamos la explotación, la pornografía, el turismo sexual y toda forma de abuso sexual de niños, niñas y adolescentes (Ley 679 de 2001).</p>'
FOOT_ES = ('<footer><div class="in"><div><h3>Touresbaratos.com</h3><p>NISSI VIP TRAVEL S.A.S<br>NIT 901167802-6 · RNT 57882<br>Av. Los Libertadores, Centro Comercial Capri, locales 36 y 37, San Andrés, Colombia</p>'
           f'<p><a href="{WA318}">WhatsApp +57 318 409 8381</a><br><a href="{WA322}">WhatsApp +57 322 212 3751</a></p></div>'
           '<div><h3>Destinos</h3><ul><li><a href="/san-andres/">Tours en San Andrés</a></li><li><a href="/cartagena/">Tours en Cartagena</a></li><li><a href="/cartagena/club-nissi-beach-islas-del-rosario/">Club Nissi Beach</a></li><li><a href="/blog/">Blog de viajes</a></li></ul></div>'
           '<div><h3>Reservas y cambios</h3><p>Separas con un abono y pagas el saldo el día del plan, antes de abordar. Cancelas sin costo con más de 24 horas de anticipación.</p></div>'
           + LEG + '</div></footer><script src="/carrito.js"></script><script src="/js/carrito-codigo.js"></script><script src="/app.js"></script>')
FOOT_EN = ('<footer><div class="in"><div><h3>Touresbaratos.com</h3><p>NISSI VIP TRAVEL S.A.S<br>NIT 901167802-6 · RNT 57882<br>Av. Los Libertadores, Centro Comercial Capri, locales 36 y 37, San Andrés Island, Colombia</p>'
           f'<p><a href="{WA318}">WhatsApp +57 318 409 8381</a><br><a href="{WA322}">WhatsApp +57 322 212 3751</a></p></div>'
           '<div><h3>Explore</h3><ul><li><a href="/en/blog/">Travel blog</a></li><li><a href="/san-andres/" hreflang="es">San Andrés tours (Spanish)</a></li><li><a href="/cartagena/club-nissi-beach-islas-del-rosario/" hreflang="es">Club Nissi Beach (Spanish)</a></li></ul></div>'
           '<div><h3>Bookings and changes</h3><p>Hold your spot with a deposit and pay the balance on the day of the tour, before boarding. Free cancellation more than 24 hours ahead.</p></div>'
           '<p class="leg">We reject the exploitation, pornography, sex tourism and any form of sexual abuse of children and adolescents (Colombian Law 679 of 2001).</p></div></footer>')

AGENCIA = {"@type": "TravelAgency", "@id": SITE + "/#agencia", "name": "Touresbaratos.com", "legalName": "NISSI VIP TRAVEL S.A.S",
           "url": SITE + "/", "logo": SITE + "/img/logo.jpg", "telephone": "+57 318 409 8381",
           "address": {"@type": "PostalAddress", "streetAddress": "Av. Los Libertadores, Centro Comercial Capri, locales 36 y 37",
                       "addressLocality": "San Andrés", "addressRegion": "San Andrés y Providencia", "addressCountry": "CO"}}

def head(lang, title, desc, url, alt_url, img, ld, kind="article"):
    loc, alt_lang, alt_loc = ("es_CO", "en", "en_US") if lang == "es" else ("en_US", "es", "es_CO")
    return (f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">\n'
            f'<link rel="canonical" href="{url}"><link rel="alternate" hreflang="{lang}" href="{url}"><link rel="alternate" hreflang="{alt_lang}" href="{alt_url}"><link rel="alternate" hreflang="x-default" href="{url if lang=="es" else alt_url}">'
            f'<meta property="og:type" content="{kind}"><meta property="og:locale" content="{loc}"><meta property="og:locale:alternate" content="{alt_loc}"><meta property="og:site_name" content="Touresbaratos.com">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{SITE}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
            + FONTS + f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>\n')

# ---------- Contenido de los artículos ----------
# Cada artículo: slug, textos y cuerpo en HTML simple. Para sumar un blog nuevo, agrega otro diccionario a POSTS.
POSTS = [{
  "es": {
    "slug": "tour-platino-san-andres",
    "title": "Tour Platino en San Andrés: Acuario, Haynes Cay y Rocky Cay",
    "h1": "Tour Platino en San Andrés: un día en pontón por El Acuario, Haynes Cay y Rocky Cay",
    "desc": "Vive el Tour Platino en San Andrés: pontón compartido por El Acuario, Haynes Cay y Rocky Cay. Horarios, qué incluye, qué llevar y cómo reservar.",
    "card": "Así es un día en pontón compartido por los cayos de San Andrés, paso a paso.",
    "cover_alt": "Pontón compartido del Tour Platino en San Andrés",
    "tour": "/san-andres/platino-ponton-rocky-cay/",
    "wa": "Hola%2C%20le%C3%AD%20el%20blog%20del%20Tour%20Platino%20y%20quiero%20reservar",
  },
  "en": {
    "slug": "san-andres-pontoon-tour",
    "title": "San Andrés Island Pontoon Tour: Acuario, Haynes Cay & Rocky Cay",
    "h1": "Tour Platino in San Andrés: a pontoon day trip to El Acuario, Haynes Cay and Rocky Cay",
    "desc": "A shared pontoon day trip in San Andrés Island to El Acuario, Haynes Cay and Rocky Cay. Schedule, what’s included, what to bring and how to book.",
    "card": "What a day on a shared pontoon around the cays of San Andrés is like, step by step.",
    "cover_alt": "Shared pontoon on the Tour Platino, San Andrés",
    "tour": "/san-andres/platino-ponton-rocky-cay/",
    "wa": "Hi%2C%20I%20read%20your%20Tour%20Platino%20blog%20and%20I%27d%20like%20to%20book",
  },
  "cover": "platino-ponton", "card_img": "/blog/img/platino-tarjeta.jpg",
}]

BODY_ES = """
<p class="ld">Si vienes a San Andrés y quieres ver el mar de siete colores de cerca, sin afanes y en buena compañía, el Tour Platino es el plan que más eligen nuestros pasajeros. Es un día completo en pontón compartido, con paradas para nadar, hacer snorkel, almorzar frente al mar y disfrutar de los bancos de arena.</p>
<p>Te contamos cómo es el día, paso a paso, para que llegues sabiendo qué esperar.</p>
<h2>Así es tu día</h2>
<ol class="linea">
<li><b>8:45 a. m. · Muelle Toninos.</b> Llegas con tu documento de identidad y nuestro equipo te recibe. Las salidas son por orden de llegada, así que llegar temprano te ayuda a salir entre los primeros. Subes a un pontón amplio, con techo, sillones cómodos, sonido y hielera a bordo.</li>
<li><b>Manglares de Old Point.</b> La primera parada es panorámica: recorres desde el pontón este bosque de manglar, uno de los rincones más verdes de la isla.</li>
<li><b>El Acuario y Haynes Cay.</b> Aquí el agua es baja y transparente, y es común ver peces de colores y rayas nadando a tu alrededor. Es el mejor momento para el snorkel. Según la marea, pasas a Haynes Cay caminando por el agua o por un puente flotante. Allí hay palmeras, sombra y restaurantes.</li>
<li><b>Almuerzo en Rocky Cay.</b> Rocky Cay es un islote rocoso rodeado de agua tranquila y clara, protegida por la barrera de arrecife. El almuerzo no está incluido, así que pides lo que se te antoje allí mismo.</li>
<li><b>Fiesta en los bancos de arena.</b> La tarde se vive con música, agua tibia hasta la cintura y las mejores fotos del viaje.</li>
<li><b>4:00 p. m. · Regreso.</b> Vuelves al muelle con el día completo y la piel con sabor a mar.</li>
</ol>
<figure><img src="/blog/img/platino-snorkel-800.webp" srcset="/blog/img/platino-snorkel-800.webp 800w, /blog/img/platino-snorkel-1280.webp 1280w" sizes="(max-width:760px) 92vw, 720px" alt="Pareja haciendo snorkel entre peces de colores en San Andrés" width="1280" height="960" loading="lazy"><figcaption>Snorkel entre peces de colores en el mar de San Andrés.</figcaption></figure>
<div class="dos-l">
<div><h2>Qué incluye</h2><ul class="chk"><li>Recorrido en pontón compartido, con techo, sonido y hielera</li><li>Paradas en los Manglares de Old Point, El Acuario, Haynes Cay, Rocky Cay y los bancos de arena</li></ul></div>
<div><h2>Qué no incluye</h2><ul class="no"><li>El ingreso al muelle, que se paga al llegar</li><li>Almuerzo y bebidas</li><li>Lo que consumas en los cayos</li></ul></div>
</div>
<h2>Qué llevar</h2>
<ul><li>Tu documento de identidad original</li><li>Bloqueador, gorra y gafas de sol</li><li>Traje de baño, toalla y una muda de ropa</li><li>Tu careta de snorkel, si tienes una</li><li>Una bolsa seca para el celular</li><li>Dinero para el almuerzo y lo que quieras comprar</li></ul>
<figure><img src="/blog/img/platino-ponton-sillones-800.webp" srcset="/blog/img/platino-ponton-sillones-800.webp 800w, /blog/img/platino-ponton-sillones-1280.webp 1280w" sizes="(max-width:760px) 92vw, 720px" alt="Sillones y techo del pontón del Tour Platino" width="1280" height="1280" loading="lazy"><figcaption>El pontón por dentro: sillones, techo y sonido.</figcaption></figure>
<h2>¿Es un buen plan con niños?</h2>
<p>Sí. Es el tour que recomendamos a familias con niños pequeños, porque es más cómodo que ir a Johnny Cay con menores de 5 años. Los niños de 0 a 4 años no pagan, y los de 5 y 6 años tienen tarifa especial. Todo menor de edad debe ir con un adulto responsable.</p>
<h2>Precio y cómo reservar</h2>
<p>El Tour Platino cuesta $85.000 por persona, desde los 7 años. Escríbenos por WhatsApp y te contamos si hay una promoción vigente para tu fecha.</p>
<p>Apartas tu cupo con un abono, y el saldo lo pagas en el muelle el día del tour. Puedes pagar por Nequi, Daviplata, transferencia, tarjeta de crédito (con un recargo del 7 %) o en efectivo en nuestra oficina de la isla.</p>
<h2>Si el clima no ayuda</h2>
<p>Si Capitanía de Puerto cierra la navegación por bandera roja, no pierdes tu dinero: te ayudamos a reprogramar el tour sin costo. Si necesitas cancelar, avísanos con más de 24 horas de anticipación y no tiene costo.</p>
<h2>Preguntas frecuentes</h2>
<details open><summary>¿Cuánto dura el Tour Platino?</summary><p>Es un plan de día completo: sales en la mañana y regresas hacia las 4:00 p. m.</p></details>
<details><summary>¿El Tour Platino va a Johnny Cay?</summary><p>No, el pontón no navega a Johnny Cay. Si quieres conocer los dos, el Combitour te lleva a Johnny Cay en lancha un día y al Tour Platino otro día.</p></details>
<details><summary>¿Cuál es la diferencia con el Pontón Deluxe y el Pontón Gold?</summary><p>El Tour Platino es colectivo. El <a href="/san-andres/ponton-deluxe/">Pontón Deluxe</a> es semiprivado, y el <a href="/san-andres/ponton-gold/">Pontón Gold</a> suma almuerzo y bebida.</p></details>
<details><summary>¿Necesito saber nadar?</summary><p>El agua en El Acuario y en los bancos de arena es baja, pero si no nadas con confianza, cuéntanos al reservar y te damos recomendaciones.</p></details>
"""

BODY_EN = """
<p class="ld">If you’re visiting San Andrés Island and want to see the famous sea of seven colors up close, at an easy pace and in good company, the Tour Platino is the trip our guests choose most. It’s a full day on a shared pontoon boat, with stops to swim, snorkel, have lunch by the sea and relax on the sandbanks.</p>
<p>Here’s how the day goes, step by step, so you know what to expect.</p>
<h2>Your day on the Tour Platino</h2>
<ol class="linea">
<li><b>8:45 a.m. · Muelle Toninos.</b> Bring your original ID and our team will meet you at the dock. Boats leave in order of arrival, so coming early helps you head out first. You’ll board a roomy pontoon with a sun roof, comfortable seats, a sound system and a cooler on board.</li>
<li><b>Old Point Mangroves.</b> The first stop is a scenic one: you cruise past this mangrove forest, one of the greenest corners of the island, from the pontoon.</li>
<li><b>El Acuario and Haynes Cay.</b> The water here is shallow and crystal clear, and it’s common to see colorful fish and stingrays swimming around you. This is the best time to snorkel. Depending on the tide, you’ll cross to Haynes Cay by wading through the water or over a floating bridge. Haynes Cay has palm trees, shade and restaurants.</li>
<li><b>Lunch at Rocky Cay.</b> Rocky Cay is a rocky islet surrounded by calm, clear water, sheltered by the barrier reef. Lunch isn’t included, so you can order whatever you like right there.</li>
<li><b>Sandbank party.</b> The afternoon is all about music, warm waist-deep water and the best photos of your trip.</li>
<li><b>4:00 p.m. · Back to the dock.</b> You return to the dock after a full day on the water.</li>
</ol>
<figure><img src="/blog/img/platino-snorkel-800.webp" srcset="/blog/img/platino-snorkel-800.webp 800w, /blog/img/platino-snorkel-1280.webp 1280w" sizes="(max-width:760px) 92vw, 720px" alt="Couple snorkeling among colorful fish in San Andrés" width="1280" height="960" loading="lazy"><figcaption>Snorkeling among colorful fish in the sea of San Andrés.</figcaption></figure>
<div class="dos-l">
<div><h2>What’s included</h2><ul class="chk"><li>Shared pontoon trip with sun roof, sound system and cooler</li><li>Stops at the Old Point Mangroves, El Acuario, Haynes Cay, Rocky Cay and the sandbanks</li></ul></div>
<div><h2>Not included</h2><ul class="no"><li>Dock entry fee, paid when you arrive</li><li>Lunch and drinks</li><li>Anything you buy on the cays</li></ul></div>
</div>
<h2>What to bring</h2>
<ul><li>Your original ID or passport</li><li>Sunscreen, a hat and sunglasses</li><li>Swimsuit, towel and a change of clothes</li><li>Your own snorkel mask, if you have one</li><li>A dry bag for your phone</li><li>Cash for lunch and anything you’d like to buy</li></ul>
<figure><img src="/blog/img/platino-ponton-sillones-800.webp" srcset="/blog/img/platino-ponton-sillones-800.webp 800w, /blog/img/platino-ponton-sillones-1280.webp 1280w" sizes="(max-width:760px) 92vw, 720px" alt="Seats and sun roof on the Tour Platino pontoon" width="1280" height="1280" loading="lazy"><figcaption>Inside the pontoon: seats, sun roof and sound system.</figcaption></figure>
<h2>Is it good for kids?</h2>
<p>Yes. It’s the tour we recommend for families with young children, because it’s more comfortable than Johnny Cay for kids under 5. Children from 0 to 4 travel free, and children aged 5 and 6 get a special rate. All minors must travel with a responsible adult.</p>
<h2>Price and booking</h2>
<p>The Tour Platino costs COP $85,000 per person, from age 7. Message us on WhatsApp to ask about any current promotion for your date.</p>
<p>You hold your spot with a deposit and pay the balance at the dock on the day of the tour. You can pay by bank transfer, Nequi, Daviplata, credit card (7% surcharge) or in cash at our office on the island.</p>
<h2>If the weather changes</h2>
<p>If the Port Authority closes the sea because of a red flag, you don’t lose your money: we’ll help you reschedule at no cost. If you need to cancel, let us know more than 24 hours ahead and there’s no charge.</p>
<h2>Frequently asked questions</h2>
<details open><summary>How long is the Tour Platino?</summary><p>It’s a full-day trip: you leave in the morning and return around 4:00 p.m.</p></details>
<details><summary>Does the Tour Platino go to Johnny Cay?</summary><p>No, the pontoon doesn’t sail to Johnny Cay. If you’d like to see both, our Combitour takes you to Johnny Cay by speedboat one day and on the Tour Platino another day.</p></details>
<details><summary>What’s the difference with the Deluxe and Gold pontoons?</summary><p>The Tour Platino is a shared group tour. The Deluxe is a semi-private pontoon, and the Gold adds lunch and a drink.</p></details>
<details><summary>Do I need to know how to swim?</summary><p>The water at El Acuario and on the sandbanks is shallow, but if you’re not a confident swimmer, tell us when you book and we’ll give you some tips.</p></details>
"""
BODIES = {"tour-platino-san-andres": BODY_ES, "san-andres-pontoon-tour": BODY_EN}

def fecha(lang):
    return "30 de diciembre de 2026" if lang == "es" else "December 30, 2026"

def cover(p, alt):
    c = p["cover"]
    return (f'<img src="/blog/img/{c}-800.webp" srcset="/blog/img/{c}-800.webp 800w, /blog/img/{c}-1280.webp 1280w" '
            f'sizes="(max-width:900px) 100vw, 46vw" alt="{esc(alt)}" width="1280" height="1280" fetchpriority="high">')

def article(p, lang):
    o, other = p[lang], p["en" if lang == "es" else "es"]
    base = "/blog/" if lang == "es" else "/en/blog/"
    obase = "/en/blog/" if lang == "es" else "/blog/"
    url, alt_url = f"{SITE}{base}{o['slug']}/", f"{SITE}{obase}{other['slug']}/"
    ld = {"@context": "https://schema.org", "@graph": [AGENCIA,
          {"@type": "BlogPosting", "headline": o["title"], "description": o["desc"], "inLanguage": "es-CO" if lang == "es" else "en",
           "image": [SITE + p["card_img"], f"{SITE}/blog/img/{p['cover']}-1280.webp"], "datePublished": PUB, "dateModified": PUB,
           "mainEntityOfPage": url, "url": url, "author": {"@id": SITE + "/#agencia"}, "publisher": {"@id": SITE + "/#agencia"}},
          {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio" if lang == "es" else "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + base},
            {"@type": "ListItem", "position": 3, "name": o["h1"], "item": url}]}]}
    es = lang == "es"
    migas = (f'<p class="migas"><a href="/">Inicio</a> / <a href="/blog/">Blog</a></p>' if es
             else '<p class="migas"><a href="/en/blog/">Travel blog</a> · <a href="/blog/' + other["slug"] + '/" hreflang="es">Leer en español</a></p>')
    if es: migas = migas.replace('</p>', ' · <a href="/en/blog/' + other["slug"] + '/" hreflang="en">Read in English</a></p>')
    cta = (f'<aside class="cta"><h2>{"Reserva tu Tour Platino" if es else "Book your Tour Platino"}</h2>'
           f'<p>{"Escríbenos por WhatsApp o visítanos en Instagram como @touresbaratos. Te atendemos personalmente desde San Andrés." if es else "Message us on WhatsApp or find us on Instagram at @touresbaratos. We’ll help you personally from San Andrés."}</p>'
           f'<div class="acc"><a class="btn" href="{WA318}?text={o["wa"]}">WhatsApp +57 318 409 8381</a><a class="btn sec" href="{WA322}?text={o["wa"]}">WhatsApp +57 322 212 3751</a></div>'
           + (f'<p class="mas"><a href="{o["tour"]}">Ver precios y calcular tu total del Platino</a></p>' if es else
              f'<p class="mas"><a href="{o["tour"]}" hreflang="es">See prices on the Platino tour page (in Spanish)</a></p>')
           + '<p class="firma">Touresbaratos · Nissi VIP Travel &amp; Tours S.A.S. · RNT 57882 · touresbaratos.com</p></aside>')
    doc = (head(lang, o["title"], o["desc"], url, alt_url, p["card_img"], ld)
           + '<body>' + (NAV_ES if es else NAV_EN)
           + '<main><header class="hero ptd bh"><img ' + cover(p, o["cover_alt"])[5:]
           + f'<div class="in">{migas}<h1>{esc(o["h1"])}</h1><p class="fe">{"Publicado el" if es else "Published"} <time datetime="{PUB}">{fecha(lang)}</time> · {"Por el equipo de Touresbaratos" if es else "By the Touresbaratos team"}</p></div>'
           + '<svg class="ola" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path fill="#ffffff" d="M0 50C220 0 420 96 720 52S1220 6 1440 48V90H0Z"/></svg></header>'
           + f'<article class="post"><div class="in">{BODIES[o["slug"]]}{cta}</div></article></main>'
           + (FOOT_ES if es else FOOT_EN) + '</body></html>\n')
    write(f"{base.strip('/')}/{o['slug']}/index.html", doc)

def listing(lang):
    es = lang == "es"
    base, obase = ("/blog/", "/en/blog/") if es else ("/en/blog/", "/blog/")
    title = "Blog de viajes a San Andrés: experiencias y consejos | Touresbaratos" if es else "San Andrés Island travel blog: tours, tips and real experiences | Touresbaratos"
    desc = ("Historias reales de nuestros tours en San Andrés y Club Nissi Beach: cómo es cada plan, qué llevar y cómo reservar." if es
            else "Real stories from our tours in San Andrés Island, Colombia: what each trip is like, what to bring and how to book.")
    ld = {"@context": "https://schema.org", "@graph": [AGENCIA, {"@type": "Blog", "name": "Blog de Touresbaratos" if es else "Touresbaratos travel blog",
          "url": SITE + base, "inLanguage": "es-CO" if es else "en", "publisher": {"@id": SITE + "/#agencia"},
          "blogPost": [{"@type": "BlogPosting", "headline": p[lang]["title"], "url": f"{SITE}{base}{p[lang]['slug']}/", "datePublished": PUB} for p in POSTS]}]}
    cards = "".join(
        f'<a class="card pt" href="{base}{p[lang]["slug"]}/"><img decoding="async" src="/blog/img/{p["cover"]}-800.webp" alt="{esc(p[lang]["cover_alt"])}" loading="lazy" width="800" height="800">'
        f'<div><h3>{esc(p[lang]["h1"])}</h3><p>{esc(p[lang]["card"])}</p><small><time datetime="{PUB}">{fecha(lang)}</time></small></div></a>' for p in POSTS)
    doc = (head(lang, title, desc, SITE + base, SITE + obase, POSTS[0]["card_img"], ld, kind="website")
           + '<body>' + (NAV_ES if es else NAV_EN)
           + '<main><header class="hero ptd bl"><div class="in">'
           + (f'<p class="migas"><a href="/">Inicio</a> / Blog · <a href="/en/blog/" hreflang="en">English</a></p><h1>Blog de viajes</h1><p class="s">Lo que vivimos cada día en el mar de San Andrés</p><p class="ld">Historias reales de nuestros tours, contadas por el equipo que los opera: cómo es cada plan, qué llevar y cómo reservar.</p>' if es else
              '<p class="migas"><a href="/blog/" hreflang="es">Español</a></p><h1>Travel blog</h1><p class="s">Real days on the sea of San Andrés Island</p><p class="ld">Stories from our own tours, told by the team that runs them: what each trip is like, what to bring and how to book.</p>')
           + '</div><svg class="ola" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path fill="#f8e8c8" d="M0 50C220 0 420 96 720 52S1220 6 1440 48V90H0Z"/></svg></header>'
           + f'<section class="arena"><div class="in"><h2>{"Últimas historias" if es else "Latest stories"}</h2><div class="cards blogs">{cards}</div></div></section></main>'
           + (FOOT_ES if es else FOOT_EN) + '</body></html>\n')
    write(f"{base.strip('/')}/index.html", doc)

for p in POSTS:
    article(p, "es"); article(p, "en")
listing("es"); listing("en")
print("ok")
