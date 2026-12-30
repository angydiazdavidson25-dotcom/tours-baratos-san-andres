# Blog de touresbaratos.com

Las páginas del blog se generan con `generar-blog.py`, en español (`/blog/`) y en inglés (`/en/blog/`).

Para sumar un blog nuevo:

1. Pon sus fotos en `blog/img/` en formato .webp (800 y 1280 px de ancho) y una tarjeta de 1200 × 630 en .jpg para redes.
2. En `generar-blog.py`, agrega un diccionario a `POSTS` con los datos de las dos versiones (título SEO, título, meta descripción, dirección, foto de portada) y su cuerpo en `BODIES`.
3. Desde la raíz del repositorio, corre `python3 tools/blog/generar-blog.py .`. Se rehacen los artículos y los dos listados.
4. Agrega las dos direcciones nuevas a `sitemap.xml`.
