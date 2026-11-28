# nythera-games

Sitio web estático de Nythera Games (GitHub Pages, dominio www.nythera.games).

- Tres idiomas con selector ES/EN/PT en la cabecera: `/`, `/en/`, `/pt/` inicio · `/nosotros/`, `/en/about/`, `/pt/sobre/` acerca de · `/cinemiau/`, `/cinemiau/en/`, `/cinemiau/pt/` página y soporte · `/cinemiau/privacidad|privacy|privacidade/` privacidad · `/cinemiau/condiciones|terms|termos/` condiciones.
- URLs de Cinemiau para las tiendas: soporte `https://www.nythera.games/cinemiau/`, privacidad `https://www.nythera.games/cinemiau/privacidad/` y condiciones `https://www.nythera.games/cinemiau/condiciones/`.

| Luciérnagas | ES | EN | PT |
| --- | --- | --- | --- |
| Página y soporte | `/luciernagas/` | `/luciernagas/en/` | `/luciernagas/pt/` |
| Privacidad | `/luciernagas/privacidad/` | `/luciernagas/privacy/` | `/luciernagas/privacidade/` |
| Condiciones | `/luciernagas/condiciones/` | `/luciernagas/terms/` | `/luciernagas/termos/` |

- URLs de Luciérnagas para las tiendas: soporte `https://www.nythera.games/luciernagas/`, privacidad `https://www.nythera.games/luciernagas/privacidad/` y condiciones `https://www.nythera.games/luciernagas/condiciones/`.

- La galería de Luciérnagas usa las capturas de Google Play 01, 02, 04 y 05 de `store/capturas/play/` del repo del juego. Portugués reutiliza las capturas en español. La tarjeta de inicio y el héroe usan el gráfico ancho de Google Play. Las imágenes del sitio están en `assets/img/luciernagas/`.

## Agregar un juego

1. Crea `tools/juegos/<slug>.json` con el mismo formato que `tools/juegos/cinemiau.json` o `tools/juegos/luciernagas.json`. Asigna `slug`, `orden` y `estado` (`proximamente` o `publicado`). El sitio ordena los juegos por `orden` y luego por `slug`.
2. Para cada idioma (`es`, `en`, `pt`), define `etiqueta` y las rutas `juego`, `privacidad` y `condiciones`, con barra inicial y final. En `pagina`, completa el logo y los textos localizados. Usa `null` para la portada o la imagen de un paso cuando falte, listas vacías para abanicos, pasos, galería o arte que no se usen y cadenas vacías para omitir textos. Cada imagen indica `src`, `ancho`, `alto` y, cuando corresponda, `alt`. El texto de privacidad admite `[texto]({privacidad})` y `[texto]({condiciones})`.
3. Coloca los `index.html` legales en las rutas indicadas. Pueden tener la cabecera y el pie vacíos (`<header class="site-header"></header>` y `<footer class="site-footer"></footer>`). El generador avisa de las páginas legales que falten. Con `"pagina": null`, el juego aparece solo en la columna «Legal» cuando tiene archivos legales.
4. Ejecuta `python3 tools/paginas.py` desde la raíz y revisa el HTML generado. Los textos del estudio, los rótulos comunes y el juego destacado se editan en `tools/paginas.py`.

## Diseño

Sistema «Noche» v1, derivado del logotipo: tokens y componentes en `style.css` (mismos nombres que el sistema de diseño publicado en claude.ai, «Nythera Games»).
- Fuentes OFL alojadas en `assets/fonts/` (Marcellus, Figtree, Josefin Sans) con sus licencias; la web no llama a Google Fonts.
- Logos en `assets/img/` recortados del original `lumen/assets/brand/nythera.png` (fondo negro; se usan con la clase `.marca`).
- Las páginas de un juego ponen `data-product` con el slug del juego en `<body>` para usar sus acentos.
- Ilustración del héroe (Nyx) generada con OpenAI a partir del logo; originales y prompt en `Juegos/_referencias/nythera-hero/`.
