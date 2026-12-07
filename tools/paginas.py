"""Genera el sitio en ES/EN/PT. Uso: python3 tools/paginas.py"""
import json
import pathlib
import re
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ['es', 'en', 'pt']
DESTACADO = 'cinemiau'
ROUTES = {
    'home': {'es': '/', 'en': '/en/', 'pt': '/pt/'},
    'about': {'es': '/nosotros/', 'en': '/en/about/', 'pt': '/pt/sobre/'},
}
LEGAL = {'privacidad': 'f_privacy', 'condiciones': 'f_terms'}
PRIVACY_LINK = re.compile(r'\[([^\]\n]+)\]\(\{(privacidad|condiciones)\}\)')
STYLESHEET = '<link rel="stylesheet" href="/style.css?v=7">'
UI = {
    'es': dict(proximamente='Próximamente', publicado='Disponible', app_store='Descargar en App Store', home='Inicio', about='Nosotros', privacy='Privacidad', terms='Condiciones', brand='Nythera Games, inicio', nav='Principal', langnav='Idioma',
               f_studio='Nythera', f_about='Acerca de nosotros', f_contact='Contacto', f_games='Nuestros juegos', f_legal='Legal',
               f_privacy='Política de privacidad', f_terms='Condiciones del servicio', f_tag='Juegos pequeños para noches tranquilas.', f_place='Santiago, Chile'),
    'en': dict(proximamente='Coming soon', publicado='Available', app_store='Download on the App Store', home='Home', about='About', privacy='Privacy', terms='Terms', brand='Nythera Games, home', nav='Main', langnav='Language',
               f_studio='Nythera', f_about='About us', f_contact='Contact', f_games='Our games', f_legal='Legal',
               f_privacy='Privacy policy', f_terms='Terms of service', f_tag='Small games for quiet nights.', f_place='Santiago, Chile'),
    'pt': dict(proximamente='Em breve', publicado='Disponível', app_store='Baixar na App Store', home='Início', about='Sobre nós', privacy='Privacidade', terms='Termos', brand='Nythera Games, início', nav='Principal', langnav='Idioma',
               f_studio='Nythera', f_about='Sobre nós', f_contact='Contato', f_games='Nossos jogos', f_legal='Informações legais',
               f_privacy='Política de privacidade', f_terms='Termos de serviço', f_tag='Jogos pequenos para noites tranquilas.', f_place='Santiago, Chile'),
}
LANGNAME = {'es': 'Español', 'en': 'English', 'pt': 'Português'}


T = {
 'es': dict(
  home_title='Nythera Games · Juegos independientes',
  home_desc='Nythera Games: estudio independiente de juegos móviles. Cinemiau: puzle de gatos y cine.',
  eyebrow='Estudio independiente', h1='Juegos pequeños para noches tranquilas',
  lead='Hacemos juegos móviles con cariño: fáciles de empezar, sin cuentas y sin letra pequeña.',
  cta1='Conocer Cinemiau',
  nyx_alt='Ilustración: Nyx, diosa de la noche, juega con su móvil en su cama bajo una luna creciente',
  games_eyebrow='Juegos pequeños para la noche', games_h2='Nuestros juegos',
  sup_eyebrow='Soporte', sup_h2='¿Tienes una duda o encontraste un problema?',
  sup_p='Escríbenos a <a href="mailto:contacto@nythera.games">contacto@nythera.games</a> e indica tu dispositivo y la versión de la app.',
  priv_h2='Privacidad'),
 'en': dict(
  home_title='Nythera Games · Independent games',
  home_desc='Nythera Games: an independent mobile game studio. Cinemiau: a cat and movie puzzle.',
  eyebrow='Independent studio', h1='Small games for quiet nights',
  lead='We make mobile games with care: easy to start, no accounts and no fine print.',
  cta1='Meet Cinemiau',
  nyx_alt='Illustration: Nyx, goddess of the night, plays on her phone in bed under a crescent moon',
  games_eyebrow='Small games for the night', games_h2='Our games',
  sup_eyebrow='Support', sup_h2='Questions or found a problem?',
  sup_p='Email <a href="mailto:contacto@nythera.games">contacto@nythera.games</a> and tell us your device and the app version.',
  priv_h2='Privacy'),
 'pt': dict(
  home_title='Nythera Games · Jogos independentes',
  home_desc='Nythera Games: estúdio independente de jogos para celular. Cinemiau: quebra-cabeça de gatos e cinema.',
  eyebrow='Estúdio independente', h1='Jogos pequenos para noites tranquilas',
  lead='Fazemos jogos para celular com carinho: fáceis de começar, sem contas e sem letras miúdas.',
  cta1='Conhecer o Cinemiau',
  nyx_alt='Ilustração: Nyx, deusa da noite, joga no celular na cama sob uma lua crescente',
  games_eyebrow='Jogos pequenos para a noite', games_h2='Nossos jogos',
  sup_eyebrow='Suporte', sup_h2='Tem uma dúvida ou encontrou um problema?',
  sup_p='Escreva para <a href="mailto:contacto@nythera.games">contacto@nythera.games</a> e informe o seu dispositivo e a versão do app.',
  priv_h2='Privacidade'),
}



def page_path(route):
    return ROOT / route.strip('/') / 'index.html'


def localized_routes(game, kind):
    return {lang: game['rutas'][lang][kind] for lang in LANGS}


def load_games():
    games = []
    for path in (ROOT / 'tools' / 'juegos').glob('*.json'):
        game = json.loads(path.read_text(encoding='utf-8'))
        games.append(game)
    games.sort(key=lambda game: (game['orden'], game['slug']))

    for game in games:
        game['legales'] = {}
        for kind in LEGAL:
            available = {}
            for lang, route in localized_routes(game, kind).items():
                path = page_path(route)
                if path.is_file():
                    available[lang] = route
                else:
                    print(f'Aviso: falta {path.relative_to(ROOT)}', file=sys.stderr)
            game['legales'][kind] = available
    return games


def text(value):
    return escape(value, quote=False)


def attr(value):
    return text(value).replace('"', '&quot;')


def link(route, label, attributes=''):
    return f'<a{attributes} href="{attr(route)}">{text(label)}</a>'


def alternates(routes, *, default=False):
    result = ''.join(f'<link rel="alternate" hreflang="{lang}" href="https://www.nythera.games{attr(route)}">\n'
                     for lang, route in routes.items())
    if default:
        result += f'<link rel="alternate" hreflang="x-default" href="https://www.nythera.games{attr(routes["es"])}">\n'
    return result


def head(lang, title, desc, routes, extra=''):
    description = f'<meta name="description" content="{attr(desc)}">\n' if desc else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{text(title)}</title>
{description}<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0B0812">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Figtree.woff2" as="font" type="font/woff2" crossorigin>
{extra}{alternates(routes, default=True)}{STYLESHEET}
</head>
'''


def header(lang, routes, games, *, mark_current=True):
    u = UI[lang]

    def nav_link(route, label):
        current = ' aria-current="page"' if mark_current and route == routes[lang] else ''
        return f'<a href="{attr(route)}"{current}>{text(label)}</a>'

    nav = nav_link(ROUTES['home'][lang], u['home'])
    nav += ''.join(nav_link(game['rutas'][lang]['juego'], game['etiqueta'][lang])
                   for game in games if game['pagina'] is not None)
    nav += nav_link(ROUTES['about'][lang], u['about'])
    current = ' aria-current="true"'
    langs = ''.join(
        f'<a href="{attr(route)}" hreflang="{code}" lang="{code}" title="{LANGNAME[code]}"{current if code == lang else ""}>{code.upper()}</a>'
        for code, route in routes.items())
    return (f'<header class="site-header"><div class="wrap"><a class="brand" href="{ROUTES["home"][lang]}" aria-label="{u["brand"]}">'
            '<img class="marca" src="/assets/img/nythera-emblem.png" alt="" width="46" height="44">'
            '<img class="marca brand-word" src="/assets/img/nythera-wordmark.png" alt="" width="132" height="30"></a>'
            f'<div class="header-end"><nav class="site-nav" aria-label="{u["nav"]}">{nav}</nav>'
            f'<nav class="lang" aria-label="{u["langnav"]}">{langs}</nav></div></div></header>')


def footer_column(label, items):
    if not items:
        return ''
    return f'<nav class="footer-col" aria-label="{label}"><h2>{label}</h2><ul>{items}</ul></nav>\n'


def footer(lang, games):
    u = UI[lang]
    game_links = ''.join(f'<li>{link(game["rutas"][lang]["juego"], game["etiqueta"][lang])}</li>'
                         for game in games if game['pagina'] is not None)
    legal_links = ''.join(
        f'<li>{link(routes[lang], game["etiqueta"][lang] + " · " + u[LEGAL[kind]])}</li>'
        for game in games for kind, routes in game['legales'].items() if lang in routes
    )
    return f'''<footer class="site-footer"><div class="wrap">
<div class="footer-brand"><img class="marca" src="/assets/img/nythera-wordmark.png" alt="Nythera Games" width="150" height="34" loading="lazy"><p>{u['f_tag']}</p><p><a href="mailto:contacto@nythera.games">contacto@nythera.games</a></p></div>
<nav class="footer-col" aria-label="{u['f_studio']}"><h2>{u['f_studio']}</h2><ul><li><a href="{ROUTES['about'][lang]}">{u['f_about']}</a></li><li><a href="mailto:contacto@nythera.games">{u['f_contact']}</a></li></ul></nav>
{footer_column(u['f_games'], game_links)}{footer_column(u['f_legal'], legal_links)}<p class="footer-legal">© 2026 Nythera Games · {u['f_place']}</p>
</div></footer>'''


def chips(lang, game):
    stores = game.get('tiendas') or {}
    platforms = ['iPhone', 'Android']
    if stores:
        soon = f"Android · {UI[lang]['proximamente']}"
        platforms = (['iPhone', 'iPad'] if stores.get('app_store') else []) + ['Android' if stores.get('google_play') else soon]
    items = ''.join(f'<li class="chip">{name}</li>' for name in platforms)
    return f'<ul class="chips"><li class="chip chip--estado">{UI[lang][game["estado"]]}</li>{items}</ul>'


def image(img, css='', *, lazy=False, style=''):
    css_attr = f' class="{css}"' if css else ''
    loading = ' loading="lazy"' if lazy else ''
    inline_style = f' style="{style}"' if style else ''
    return (f'<img{css_attr} src="{attr(img["src"])}" alt="{attr(img.get("alt", ""))}" '
            f'width="{img["ancho"]}" height="{img["alto"]}"{loading}{inline_style}>')


def paragraph(value, css=''):
    if not value:
        return ''
    css_attr = f' class="{css}"' if css else ''
    return f'<p{css_attr}>{text(value)}</p>'


def heading(tag, value, ident=''):
    if not value:
        return ''
    id_attr = f' id="{ident}"' if ident else ''
    return f'<{tag}{id_attr}>{text(value)}</{tag}>'


def actions(route, label):
    if not label:
        return ''
    button = link(route, label, ' class="btn btn--primary"')
    return f'<div class="actions">{button}</div>\n'


def store_buttons(lang, game):
    url = (game.get('tiendas') or {}).get('app_store')
    return actions(url, UI[lang]['app_store']) if url else ''


def fan(images, css, *, lazy=False):
    if not images:
        return ''
    posters = ''.join(image(img, 'poster', lazy=lazy) + '\n' for img in images)
    return f'<div class="{css}" aria-hidden="true">\n{posters}</div>\n'


def card(lang, game):
    page = game['pagina']
    t = page['textos'][lang]
    route = game['rutas'][lang]['juego']
    art = fan(page['abanico_inicio'][lang], 'posters', lazy=True)
    if not art and page['portada']:
        art = image(page['portada'], 'game-cover', lazy=True) + '\n'
    title = heading('h3', t['titulo'])
    description = paragraph(t['tarjeta'])
    if title:
        title += '\n'
    if description:
        description += '\n'
    return f'''<article class="game" data-product="{attr(game['slug'])}">
<div class="game-text">
{image(page['logo'], 'game-logo', lazy=page['portada'] is None)}
{title}{chips(lang, game)}
{description}{actions(route, t['boton'])}</div>
{art}</article>
'''


def home(lang, games):
    t = T[lang]
    listed = [game for game in games if game['pagina'] is not None]
    cta, cards = '', ''
    if listed:
        featured = next((game for game in listed if game['slug'] == DESTACADO), listed[0])
        data = featured['pagina']['textos'][lang]
        label = t['cta1'] if featured['slug'] == DESTACADO else data['boton'] or featured['etiqueta'][lang]
        cta = actions(featured['rutas'][lang]['juego'], label)
        cards = f'''<section class="section" aria-labelledby="juegos">
<div class="wrap">
<div class="section-head">
<p class="eyebrow">{t['games_eyebrow']}</p>
<h2 id="juegos">{t['games_h2']}</h2>
</div>
{''.join(card(lang, game) for game in listed)}</div>
</section>

'''
    return head(lang, t['home_title'], t['home_desc'], ROUTES['home'],
                '<link rel="preload" as="image" href="/assets/img/nyx-hero.jpg" media="(min-width:821px)">\n') + f'''<body>
{header(lang, ROUTES['home'], games)}
<main>
<section class="hero-nyx">
<div class="wrap">
<div class="hero-card">
<picture><source media="(max-width:820px)" srcset="/assets/img/nyx-hero-movil.jpg"><img class="hero-bg" src="/assets/img/nyx-hero.jpg" alt="{t['nyx_alt']}" width="1536" height="1024"></picture>
<div class="hero-text">
<p class="eyebrow">{t['eyebrow']}</p>
<h1 class="display">{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
{cta}</div>
</div>
</div>
</section>

{cards}</main>
{footer(lang, games)}
</body>
</html>
'''


def section(ident, title, content, *, eyebrow=''):
    aria = f' aria-labelledby="{ident}"' if title else ''
    header = paragraph(eyebrow, 'eyebrow') + heading('h2', title, ident)
    intro = f'<div class="section-head">{header}</div>\n' if header else ''
    return f'''<section class="section"{aria}>
<div class="wrap">
{intro}{content}</div>
</section>

'''


def how_to(steps, t, play):
    illustrated = any(step['imagen'] for step in steps)
    items = []
    for n, step in enumerate(steps, 1):
        art = image(step['imagen'], 'captura', lazy=True) if step['imagen'] else ''
        number = f'<p class="paso-num">{n:02d}</p>' if illustrated else ''
        title = heading('h3', step['titulo'])
        body = paragraph(step['texto'])
        if art or title or body:
            items.append(f'<li class="paso">{art}{number}{title}{body}</li>\n')
    content = ''
    if items:
        css = 'pasos' if illustrated else 'pasos pasos--texto'
        content = f'<ol class="{css}">\n{"".join(items)}</ol>\n'
    if content or play or t['como_titulo'] or t['como_etiqueta']:
        return section('como', t['como_titulo'], content + play, eyebrow=t['como_etiqueta'])
    return ''


def play_block(t):
    title = heading('h3', t['jugar_titulo'])
    items = ''.join(f'<li>{text(item)}</li>' for item in t['jugar'] if item)
    if not title and not items:
        return ''
    listing = f'<ul class="stars">{items}</ul>' if items else ''
    return f'<div class="jugar">{title}{listing}</div>\n'


def gallery(images, title, play):
    items = ''.join(f'<li>{image(img, "poster", lazy=True)}</li>\n' for img in images)
    label = ' aria-labelledby="capturas"' if title else ''
    content = f'<ul class="cartelera capturas"{label} tabindex="0">\n{items}</ul>\n'
    return section('capturas', title, content + play)


def artwork(images, t):
    items = ''.join(f'<li><figure>{image(img, "poster", lazy=True)}'
                    f'{heading("figcaption", img["titulo"])}</figure></li>\n' for img in images)
    return section('cartelera', t['arte_titulo'], f'<ul class="cartelera">\n{items}</ul>\n',
                   eyebrow=t['arte_etiqueta'])


def privacy_paragraph(copy, routes):
    parts = []
    end = 0
    for match in PRIVACY_LINK.finditer(copy):
        label, kind = match.groups()
        parts.append(text(copy[end:match.start()]))
        parts.append(link(routes[kind], label) if kind in routes else text(label))
        end = match.end()
    parts.append(text(copy[end:]))
    return f'<p>{"".join(parts)}</p>\n', end > 0


def support(lang, game, t):
    studio = T[lang]
    routes = {kind: urls[lang] for kind, urls in game['legales'].items() if lang in urls}
    privacy, inline = privacy_paragraph(t['privacidad'], routes) if t['privacidad'] else ('', False)
    if routes and not inline:
        items = ''.join(f'<li>{link(route, UI[lang][LEGAL[kind]])}</li>\n' for kind, route in routes.items())
        privacy += f'<ul>\n{items}</ul>\n'
    if privacy:
        privacy = f'<h2>{studio["priv_h2"]}</h2>\n' + privacy
    notice = paragraph(t['aviso'], 'muted')
    if notice:
        notice += '\n'
    return f'''<section class="section" aria-labelledby="soporte">
<div class="wrap">
<div class="section-head">
<p class="eyebrow">{studio['sup_eyebrow']}</p>
<h2 id="soporte">{studio['sup_h2']}</h2>
<p>{studio['sup_p']}</p>
{privacy}{notice}</div>
</div>
</section>
'''


def game_page(lang, game, games):
    page = game['pagina']
    t = page['textos'][lang]
    routes = localized_routes(game, 'juego')
    if page['portada']:
        logo = image(page['logo'], 'game-logo')
        art = f'<div class="hero-art">{image(page["portada"], "game-cover")}</div>\n'
    else:
        logo = image(page['logo'], style='width:min(100%,340px);margin:0 0 var(--s-4) -10px')
        art = fan(page['abanico_portada'][lang], 'hero-art posters')
    title = heading('h1', t['titulo'])
    lead = paragraph(t['bajada'], 'lead')
    intro = ''.join(element + '\n' for element in (title, lead) if element)
    play = play_block(t)
    images = page['galeria'][lang]
    how = how_to(page['pasos'][lang], t, '' if images else play)
    screenshots = gallery(images, t['galeria_titulo'], play) if images else ''
    posters = artwork(page['arte'][lang], t) if page['arte'][lang] else ''
    page_title = t.get('titulo_pagina') or f'{t["titulo"] or game["etiqueta"][lang]} · Nythera Games'
    return head(lang, page_title, t['descripcion'], routes) + f'''<body data-product="{attr(game['slug'])}">
{header(lang, routes, games)}
<main>
<section class="hero">
<div class="cielo" aria-hidden="true"></div>
<div class="wrap">
<div class="hero-text">
{logo}
{intro}{chips(lang, game)}
{store_buttons(lang, game)}</div>
{art}</div>
</section>

{how}{screenshots}{posters}{support(lang, game, t)}</main>
{footer(lang, games)}
</body>
</html>
'''


A = {
 'es': dict(
  title='Acerca de nosotros · Nythera Games',
  desc='Nythera Games es un estudio independiente de juegos móviles en Santiago, Chile. Hacemos juegos tranquilos, sin cuentas y sin letra pequeña.',
  eyebrow='Acerca de nosotros', h1='Somos Nythera Games',
  lead='Un estudio independiente de juegos móviles con base en Santiago, Chile.',
  emblem_alt='Emblema de Nythera: una mujer bajo una luna creciente y tres estrellas',
  who_eyebrow='Quiénes somos', who_h2='Un estudio pequeño, a propósito',
  who=['Nythera es un estudio independiente: no dependemos de una editorial ni de inversionistas. Creamos juegos para iPhone y Android, desde la primera idea hasta su publicación en las tiendas.',
       'Ser pequeños nos permite cuidar cada detalle y responder nosotros mismos cada correo.'],
  name_h3='Por qué «Nythera»',
  name_p='El nombre viene de Nyx, la diosa griega de la noche. Pensamos nuestros juegos para el final del día: partidas cortas y tranquilas para jugar en la cama o en el sillón.',
  aim_eyebrow='Nuestra finalidad', aim_h2='Juegos que respetan tu tiempo',
  aims=[('Para relajarse', 'Partidas cortas, sin prisa ni cronómetros que estresen.'),
        ('Sin cuentas', 'No pedimos registros: tu progreso se guarda en tu dispositivo.'),
        ('Claros con el dinero', 'Si un juego tiene anuncios, decimos dónde aparecen y cómo quitarlos.'),
        ('En tu idioma', 'Publicamos en español, inglés y portugués.')],
  facts_eyebrow='En pocas palabras',
  facts=[('Ubicación', 'Santiago, Chile'), ('Plataformas', 'iPhone y Android'), ('Idiomas', 'Español, English, Português'), ('Primer juego', None), ('Contacto', '<a href="mailto:contacto@nythera.games">contacto@nythera.games</a>')]),
 'en': dict(
  title='About us · Nythera Games',
  desc='Nythera Games is an independent mobile game studio in Santiago, Chile. We make calm games with no accounts and no fine print.',
  eyebrow='About us', h1='We are Nythera Games',
  lead='An independent mobile game studio based in Santiago, Chile.',
  emblem_alt='Nythera emblem: a woman under a crescent moon and three stars',
  who_eyebrow='Who we are', who_h2='A small studio, on purpose',
  who=['Nythera is an independent studio: we do not depend on a publisher or investors. We make games for iPhone and Android, from the first idea to the store release.',
       'Being small lets us care for every detail and answer every email ourselves.'],
  name_h3='Why «Nythera»',
  name_p='The name comes from Nyx, the Greek goddess of the night. We design our games for the end of the day: short, calm sessions to play in bed or on the couch.',
  aim_eyebrow='Our purpose', aim_h2='Games that respect your time',
  aims=[('Made to unwind', 'Short sessions, no rush and no stressful timers.'),
        ('No accounts', 'No sign-ups: your progress stays on your device.'),
        ('Clear about money', 'If a game has ads, we say where they appear and how to remove them.'),
        ('In your language', 'We publish in Spanish, English and Portuguese.')],
  facts_eyebrow='At a glance',
  facts=[('Location', 'Santiago, Chile'), ('Platforms', 'iPhone and Android'), ('Languages', 'Español, English, Português'), ('First game', None), ('Contact', '<a href="mailto:contacto@nythera.games">contacto@nythera.games</a>')]),
 'pt': dict(
  title='Sobre nós · Nythera Games',
  desc='A Nythera Games é um estúdio independente de jogos para celular em Santiago, Chile. Fazemos jogos tranquilos, sem contas e sem letras miúdas.',
  eyebrow='Sobre nós', h1='Somos a Nythera Games',
  lead='Um estúdio independente de jogos para celular com sede em Santiago, Chile.',
  emblem_alt='Emblema da Nythera: uma mulher sob uma lua crescente e três estrelas',
  who_eyebrow='Quem somos', who_h2='Um estúdio pequeno, de propósito',
  who=['A Nythera é um estúdio independente: não dependemos de uma editora nem de investidores. Criamos jogos para iPhone e Android, da primeira ideia até a publicação nas lojas.',
       'Ser pequenos nos permite cuidar de cada detalhe e responder nós mesmos a cada e-mail.'],
  name_h3='Por que «Nythera»',
  name_p='O nome vem de Nyx, a deusa grega da noite. Pensamos nossos jogos para o fim do dia: partidas curtas e tranquilas para jogar na cama ou no sofá.',
  aim_eyebrow='Nossa finalidade', aim_h2='Jogos que respeitam o seu tempo',
  aims=[('Para relaxar', 'Partidas curtas, sem pressa e sem cronômetros estressantes.'),
        ('Sem contas', 'Não pedimos cadastro: o seu progresso fica no seu dispositivo.'),
        ('Claros com o dinheiro', 'Se um jogo tem anúncios, dizemos onde aparecem e como removê-los.'),
        ('No seu idioma', 'Publicamos em espanhol, inglês e português.')],
  facts_eyebrow='Em poucas palavras',
  facts=[('Localização', 'Santiago, Chile'), ('Plataformas', 'iPhone e Android'), ('Idiomas', 'Español, English, Português'), ('Primeiro jogo', None), ('Contato', '<a href="mailto:contacto@nythera.games">contacto@nythera.games</a>')]),
}


def about(lang, games):
    a = A[lang]
    who = ''.join(f'<p>{p}</p>\n' for p in a['who'])
    aims = ''.join(f'<li><h3>{x}</h3><p>{y}</p></li>\n' for x, y in a['aims'])
    first = next((game for game in games if game['pagina'] is not None), None)
    facts = []
    for label, value in a['facts']:
        if value is None:
            if first is None:
                continue
            title = first['pagina']['textos'][lang]['titulo'] or first['etiqueta'][lang]
            value = link(first['rutas'][lang]['juego'], title)
        facts.append(f'<div><dt>{label}</dt><dd>{value}</dd></div>\n')
    return head(lang, a['title'], a['desc'], ROUTES['about']) + f'''<body>
{header(lang, ROUTES['about'], games)}
<main>
<section class="hero hero--about">
<div class="cielo" aria-hidden="true"></div>
<div class="wrap">
<div class="hero-text">
<p class="eyebrow">{a['eyebrow']}</p>
<h1 class="display">{a['h1']}</h1>
<p class="lead">{a['lead']}</p>
</div>
<img class="hero-art marca" src="/assets/img/nythera-emblem.png" alt="{a['emblem_alt']}" width="560" height="535">
</div>
</section>

<section class="section" aria-labelledby="quienes">
<div class="wrap split">
<div class="section-head"><p class="eyebrow">{a['who_eyebrow']}</p><h2 id="quienes">{a['who_h2']}</h2></div>
<div class="prose">
{who}<h3>{a['name_h3']}</h3>
<p>{a['name_p']}</p>
</div>
</div>
</section>

<section class="section" aria-labelledby="finalidad">
<div class="wrap">
<div class="section-head"><p class="eyebrow">{a['aim_eyebrow']}</p><h2 id="finalidad">{a['aim_h2']}</h2></div>
<ul class="rasgos">
{aims}</ul>
</div>
</section>

<section class="section" aria-labelledby="datos">
<div class="wrap">
<div class="section-head"><p class="eyebrow" id="datos">{a['facts_eyebrow']}</p></div>
<dl class="facts">
{''.join(facts)}</dl>
</div>
</section>
</main>
{footer(lang, games)}
</body>
</html>
'''


def write(path, content):
    rendered = content.encode('utf-8')
    if path.is_file() and path.read_bytes() == rendered:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(rendered)
    print('wrote', path.relative_to(ROOT))


def update_existing(path, lang, routes, games, *, legal=True):
    content = path.read_text(encoding='utf-8')
    content, headers = re.subn(r'<header class="site-header">.*?</header>',
                               lambda match: header(lang, routes, games, mark_current=legal), content, flags=re.S)
    content, footers = re.subn(r'<footer class="site-footer">.*?</footer>',
                               lambda match: footer(lang, games), content, flags=re.S)
    assert headers == footers == 1, path
    alts = ''
    if legal:
        content = re.sub(r'<link rel="alternate" hreflang[^>]*>\n', '', content)
        alts = alternates(routes)
    content = re.sub(r'<link rel="stylesheet" href="/style\.css(?:\?v=\d+)?">',
                     lambda match: alts + STYLESHEET, content)
    if not legal and '<p lang="en">' not in content:
        content = content.replace(
            '<p>Esta página no existe. <a href="/">Volver al inicio</a>.</p>',
            '<p>Esta página no existe. <a href="/">Volver al inicio</a>.</p><p lang="en">This page does not exist. <a href="/en/">Go to the home page</a>.</p><p lang="pt">Esta página não existe. <a href="/pt/">Voltar ao início</a>.</p>')
    write(path, content)


def main():
    games = load_games()
    for lang in LANGS:
        write(page_path(ROUTES['home'][lang]), home(lang, games))
        write(page_path(ROUTES['about'][lang]), about(lang, games))
        for game in games:
            if game['pagina'] is not None:
                write(page_path(game['rutas'][lang]['juego']), game_page(lang, game, games))

    for game in games:
        for routes in game['legales'].values():
            for lang, route in routes.items():
                update_existing(page_path(route), lang, routes, games)
    update_existing(ROOT / '404.html', 'es', ROUTES['home'], games, legal=False)


if __name__ == '__main__':
    main()
