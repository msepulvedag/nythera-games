# nythera-games

Sitio estático de Nythera Games (GitHub Pages, dominio www.nythera.games).

## Estructura
- `/` es la habitación de Nyx (`index.html` y `recursos/`), generada desde `Nythera Labs/sitio/habitacion-nyx/` con `publicar-sitio.py`. No se edita a mano.
- `/legal/` es el directorio de privacidad y condiciones de cada juego.
- Documentos de cada juego, escritos a mano (no cambiar estas rutas: están publicadas en las apps y tiendas): `/{juego}/{documento}/` con juegos `cinemiau`, `luciernagas` y `glaciko`; documentos ES `privacidad` y `condiciones`, EN `privacy` y `terms`, PT `privacidade` y `termos`.
- `/{juego}/`, `/{juego}/en/` y `/{juego}/pt/` son páginas mínimas de soporte: las tiendas las usan como URL de soporte.
- `/nosotros/`, `/en/`, `/pt/`, `/en/about/` y `/pt/sobre/` redirigen a la portada.
- `app-ads.txt`, `CNAME` y `404.html` en la raíz. Contacto: `contacto@nythera.games`.
- Estilo de las páginas internas: `legal/legal.css`. La plantilla de legales y soporte está en `habitacion-nyx/restilar-paginas.py`.

## Agregar un juego
Crear `/{juego}/` (soporte) y los seis documentos con la misma plantilla que los demás, y añadirlos a `legal/index.html`. Mantener el dominio y las rutas exactas.
