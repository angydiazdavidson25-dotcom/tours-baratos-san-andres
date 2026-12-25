# Estilos de guia.html

`css/guia.css` se genera con Tailwind CSS v3 a partir de las clases usadas en `guia.html`.
Si agregas clases nuevas a `guia.html`, vuelve a generarlo desde la raíz del repositorio:

```
npx tailwindcss@3 -c tools/tailwind.config.js -i tools/guia-tailwind.css -o css/guia.css --minify
```
