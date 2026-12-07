"""Renderizadores de páginas do Açaí Hacker Club."""
import pathlib

from generator.loaders import (
    load_fragment,
    load_json_if_exists,
    validate_article_record,
    validate_lab_record,
    validate_project_record,
)
from generator.templates import asset_href, esc, render_page, route_href

PRINCIPLES = [
    ("01", "Liberdade para experimentar", "Explorar circuitos, códigos e ideias sem medo de errar."),
    ("02", "Compartilhamento de conhecimento", "Documentar aprendizados para que qualquer pessoa possa reproduzir."),
    ("03", "Aprendizado pela prática", "Entender teoria na bancada, medindo, testando e depurando."),
    ("04", "Curiosidade intelectual", "Questionar como os sistemas funcionam por dentro."),
    ("05", "Colaboração e software livre", "Construir em comunidade com licenças abertas e transparentes."),
    ("06", "Autonomia tecnológica", "Reduzir dependência de caixas-pretas proprietárias."),
    ("07", "Respeito à privacidade e à ética", "Experimentar com consentimento, segurança e responsabilidade."),
    ("08", "Reaproveitamento de equipamentos", "Combater o descarte eletrônico recuperando hardware útil."),
    ("09", "Tecnologia com raízes amazônicas", "Valorizar a cultura paraense e os desafios reais da região."),
    ("10", "Acessibilidade ao conhecimento", "Linguagem clara e acolhedora para quem está começando."),
]

ECOSYSTEM = [
    "MicroPython", "Python", "ESP32", "Arduino", "Raspberry Pi",
    "MQTT", "KiCad", "Linux", "PlatformIO", "GitHub",
]


def _render_hero(preview: bool) -> str:
    bg = asset_href("assets/illustrations/belem-sunset.svg", 0, preview)
    emblem = asset_href("assets/emblems/ahc-emblem.svg", 0, preview)
    manifesto_url = route_href("manifesto", 0, preview)
    projetos_url = route_href("projetos", 0, preview)
    return (
        '<section class="hero">'
        f'<div class="hero-bg"><img src="{esc(bg)}" alt="" class="pixel-art"></div>'
        '<div class="hero-tech-grid" aria-hidden="true"></div>'
        '<div class="hero-scrim"></div>'
        '<div class="container hero-grid">'
        '<div>'
        '<p class="eyebrow eyebrow-pill"><svg width="16" height="16" aria-hidden="true"><use href="#icon-chip"/></svg> HARDWARE · CODE · COMMUNITY</p>'
        '<h1>Cultivando a <span class="highlight">curiosidade</span>.<br>Construindo o futuro.</h1>'
        '<p class="lead">Uma comunidade independente dedicada à eletrônica, ao MicroPython, aos sistemas embarcados e à experimentação tecnológica na Amazônia.</p>'
        '<p>Não queremos apenas consumir tecnologia. Queremos construir, modificar, reparar e reinventar.</p>'
        '<div class="btn-row">'
        f'<a class="btn btn-primary" href="{esc(projetos_url)}">Explore nossos projetos</a>'
        f'<a class="btn btn-secondary" href="{esc(manifesto_url)}">Conheça nosso manifesto</a>'
        '</div>'
        '<p class="hero-sig">Nascido no Pará. Construído pela comunidade.</p>'
        '</div>'
        '<aside class="hero-emblem-card" aria-label="Emblema institucional Açaí Hacker Club">'
        f'<img src="{esc(emblem)}" alt="Emblema oficial Açaí Hacker Club em pixel art" width="288" height="264" class="pixel-art">'
        '<p class="eyebrow" style="margin-top:12px">Amazonian Retrofuturism</p>'
        '</aside>'
        '</div></section>'
    )


def _render_hardware_lab(preview: bool) -> str:
    board_img = asset_href("assets/illustrations/esp32-c6-lab.svg", 0, preview)
    return (
        '<section id="ahc-hardware-lab" class="section" aria-labelledby="hw-lab-title">'
        '<div class="container">'
        '<div class="section-header">'
        '<p class="eyebrow"><svg width="16" height="16" aria-hidden="true"><use href="#icon-terminal"/></svg> SIMULADOR DEMONSTRATIVO</p>'
        '<h2 id="hw-lab-title">AHC Hardware Lab</h2>'
        '<p class="lead">Do código ao mundo físico.</p>'
        '</div>'
        '<div class="lab-console-wrap">'
        '<div class="lab-console-bar"><span>AHC-BENCH // ESP32-C6 · MicroPython REPL</span><span class="badge badge-gold">Simulação Interativa</span></div>'
        '<div class="lab-panel">'
        '<div>'
        f'<img src="{esc(board_img)}" alt="ESP32-C6 em pixel art conectado a LED e sensor virtual" width="560" height="300" class="pixel-art">'
        '<div class="lab-telemetry">'
        '<div class="metric-box"><small>Microcontrolador</small><strong>ESP32-C6</strong></div>'
        '<div class="metric-box"><small>Firmware</small><strong>MicroPython</strong></div>'
        '<div class="metric-box"><small>GPIO selecionado</small><strong id="lab-gpio-value">GPIO 10</strong></div>'
        '<div class="metric-box"><small>Temperatura demonstrativa</small><strong id="lab-temp-value">29.5 °C (simulado)</strong></div>'
        '<div class="metric-box"><small>Estado do LED</small><strong><span id="lab-led-dot" class="led-indicator is-on" aria-hidden="true"></span><span id="lab-led-state">LIGADO (HIGH)</span></strong></div>'
        '<div class="metric-box"><small>Conectividade / Atualização</small><strong>Wi-Fi Simulado · 1,5 s</strong></div>'
        '</div>'
        '<div aria-label="Gráfico de telemetria simulada" style="background:#080E1A;border:1px solid #394568;padding:10px">'
        '<small style="font-family:var(--font-mono);color:var(--color-text-secondary)">Telemetria simulada (°C)</small>'
        '<div id="lab-telemetry-chart" style="height:48px;display:flex;align-items:flex-end;margin-top:6px"></div>'
        '</div>'
        '</div>'
        '<div>'
        '<div class="terminal-box">'
        '<div class="terminal-head"><span>REPL · main.py (somente demonstração)</span>'
        '<button type="button" class="btn btn-secondary btn-sm" data-copy-target="lab-micropython-code">Copiar código</button>'
        '</div>'
        '<pre><code id="lab-micropython-code">from machine import Pin\n'
        'from time import sleep\n\n'
        'led = Pin(10, Pin.OUT)\n\n'
        'while True:\n'
        '    led.value(1)\n'
        '    sleep(1)\n'
        '    led.value(0)\n'
        '    sleep(1)</code></pre>'
        '</div>'
        '<div class="lab-controls">'
        '<label for="lab-gpio">GPIO: '
        '<select id="lab-gpio" style="background:var(--color-background);color:var(--color-text);border:1px solid var(--color-border);padding:6px 10px">'
        '<option value="2">GPIO 2</option><option value="4">GPIO 4</option><option value="5">GPIO 5</option>'
        '<option value="10" selected>GPIO 10</option><option value="18">GPIO 18</option>'
        '</select></label>'
        '<label for="lab-temp">Temp (°C): <input id="lab-temp" type="range" min="15" max="45" step="0.5" value="29.5"></label>'
        '<button id="lab-led-toggle" type="button" class="btn btn-primary btn-sm">Apagar LED virtual</button>'
        '<button id="lab-run-toggle" type="button" class="btn btn-secondary btn-sm">Pausar demonstração</button>'
        '</div>'
        '<div class="notice-box notice-warn" role="note">'
        '<strong>Aviso de simulação:</strong> Este painel é uma demonstração interativa em navegador (sem execução de código Python arbitrário e sem sensores físicos conectados). Ao montar em bancada, adapte o pino GPIO à sua placa física e utilize resistor limitador adequado ao LED.'
        '</div>'
        '</div>'
        '</div>'
        '</div>'
        '</div></section>'
    )


def _render_ecosystem() -> str:
    items = "".join(f'<li class="eco-item">{esc(name)}</li>' for name in ECOSYSTEM)
    return (
        '<section class="section section-alt" aria-labelledby="eco-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">ECOSSISTEMA TECNOLÓGICO</p>'
        '<h2 id="eco-title">Ferramentas para construir o futuro.</h2>'
        '<p class="lead">Tecnologias estudadas e utilizadas nos experimentos da comunidade (sem vínculo comercial ou patrocínio).</p>'
        '</div>'
        f'<ul class="eco-strip">{items}</ul>'
        '</div></section>'
    )


def _render_manifesto_summary(preview: bool) -> str:
    bancada = asset_href("assets/illustrations/bancada.svg", 0, preview)
    manifesto_url = route_href("manifesto", 0, preview)
    contact_url = route_href("contato", 0, preview)
    return (
        '<section id="manifesto" class="section" aria-labelledby="manifesto-title">'
        '<div class="container grid-2" style="align-items:center">'
        '<div>'
        '<p class="eyebrow">MANIFESTO</p>'
        '<h2 id="manifesto-title">Não somos apenas uma comunidade. Estamos construindo um laboratório coletivo.</h2>'
        '<p>O Açaí Hacker Club é uma iniciativa independente dedicada à cultura hacker, à experimentação tecnológica e ao compartilhamento de conhecimento na Amazônia.</p>'
        '<p>No futuro, pretendemos estabelecer um modelo associativo sustentável para aquisição de equipamentos e realização de oficinas. <strong>Não se trata apenas de pagar por acesso. Trata-se de construir algo que pertence à comunidade.</strong></p>'
        '<ul class="check-list">'
        '<li>Hardware aberto, software livre e direito de reparar</li>'
        '<li>Documentação acessível para iniciantes na Amazônia</li>'
        '<li>Experimentos reproduzíveis com segurança elétrica</li>'
        '</ul>'
        '<div class="notice-box"><p>Desmontamos para entender. Programamos para transformar. Experimentamos para aprender. Compartilhamos para evoluir. <strong>Do Pará para o mundo.</strong></p></div>'
        '<div class="btn-row">'
        f'<a class="btn btn-primary" href="{esc(contact_url)}">Participe da comunidade</a>'
        f'<a class="btn btn-secondary" href="{esc(manifesto_url)}">Ler manifesto completo</a>'
        '</div>'
        '</div>'
        '<figure class="card manifesto-frame">'
        f'<img src="{esc(bancada)}" alt="Ilustração em pixel art de bancada de eletrônica retrô" width="560" height="360" class="pixel-art">'
        '<div class="floating-badge"><strong>Belém · Pará</strong><br>Comunidade em Formação</div>'
        '<figcaption class="lead" style="font-size:.9rem;margin:0">Cultura de bancada: hardware aberto, código e experimentação.</figcaption>'
        '</figure>'
        '</div></section>'
    )


def _render_principles() -> str:
    cards = "".join(
        '<article class="card">'
        f'<span class="card-num">{esc(num)}</span>'
        f'<h3>{esc(title)}</h3>'
        f'<p>{esc(desc)}</p>'
        '</article>'
        for num, title, desc in PRINCIPLES
    )
    return (
        '<section id="principios" class="section section-alt" aria-labelledby="principios-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">CULTURA HACKER</p>'
        '<h2 id="principios-title">Princípios que orientam a comunidade</h2>'
        '</div>'
        f'<div class="principles-grid">{cards}</div>'
        '</div></section>'
    )


def _render_labs_section(labs: list[dict], depth: int, preview: bool) -> str:
    labs_url = route_href("laboratorios", depth, preview)
    cards = []
    for lab in labs:
        img = asset_href(lab["illustration"], depth, preview)
        techs = "".join(f'<li class="badge">{esc(t)}</li>' for t in lab["technologies"])
        target = route_href("projetos", depth, preview, "#projetos")
        cards.append(
            f'<article id="{esc(lab["slug"])}" class="card service-card">'
            f'<span class="card-num">{esc(lab["id"])}</span>'
            f'<img src="{esc(img)}" alt="{esc(lab["illustration_alt"])}" width="280" height="160" class="pixel-art">'
            f'<h3>{esc(lab["title"])}</h3>'
            f'<p>{esc(lab["description"])}</p>'
            f'<ul class="badge-list">{techs}</ul>'
            f'<a class="service-arrow" href="{esc(target)}">Explorar área →</a>'
            '</article>'
        )
    return (
        '<section id="laboratorios" class="section" aria-labelledby="labs-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">TRILHAS TEMÁTICAS PROPOSTAS</p>'
        '<h2 id="labs-title">Áreas de experimentação</h2>'
        '<p class="lead">Estas áreas representam trilhas temáticas de estudo e experimentação propostas pela comunidade, e não instalações físicas já existentes.</p>'
        '</div>'
        f'<div class="grid-3">{"".join(cards)}</div>'
        f'<div class="btn-row btn-row-center"><a class="btn btn-secondary" href="{esc(labs_url)}">Ver todas as trilhas</a></div>'
        '</div></section>'
    )


def _render_projects_catalog(projects: list[dict], depth: int, preview: bool, is_home: bool = False) -> str:
    proj_url = route_href("projetos", depth, preview)
    filters = ["todos", "Iniciante", "Intermediario", "Avancado", "MicroPython", "Arduino", "ESP32", "IoT", "Eletrônica"]
    filter_labels = {"todos": "Todos", "Intermediario": "Intermediário", "Avancado": "Avançado"}
    filter_btns = "".join(
        f'<button type="button" class="filter-btn{" is-active" if f == "todos" else ""}" data-filter="{esc(f)}">'
        f'{esc(filter_labels.get(f, f))}</button>'
        for f in filters
    )
    cards = []
    for p in projects:
        tags = ",".join([p["level"]] + p["technologies"])
        img = asset_href(p["cover"], depth, preview)
        doc_href = route_href(f'projetos/{p["slug"]}', depth, preview)
        tech_badges = "".join(f'<li class="badge">{esc(t)}</li>' for t in p["technologies"])
        cards.append(
            f'<article class="card" data-project-card data-tags="{esc(tags)}">'
            f'<img src="{esc(img)}" alt="{esc(p["cover_alt"])}" width="280" height="150" class="pixel-art">'
            f'<div class="badge-list"><span class="badge badge-gold">{esc(p["level"])}</span>'
            f'<span class="badge badge-warn">{esc(p["status"])}</span></div>'
            f'<h3>{esc(p["title"])}</h3>'
            f'<p>{esc(p["summary"])}</p>'
            f'<ul class="badge-list">{tech_badges}</ul>'
            f'<p style="font-size:.88rem;color:var(--color-text-secondary)"><strong>Componentes:</strong> {esc(", ".join(p["components"]))}</p>'
            f'<a class="btn btn-primary btn-sm" href="{esc(doc_href)}">Abrir documentação</a>'
            '</article>'
        )
    cta = f'<div class="btn-row"><a class="btn btn-secondary" href="{esc(proj_url)}">Ver catálogo completo</a></div>' if is_home else ""
    return (
        '<section id="projetos" class="section section-alt" aria-labelledby="proj-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">CATÁLOGO DE PROJETOS</p>'
        '<h2 id="proj-title">Da curiosidade ao primeiro circuito.</h2>'
        '<p class="lead">Estrutura preparada para 10 projetos iniciantes, 10 intermediários e 10 avançados. Projetos ainda não executados em bancada são identificados explicitamente.</p>'
        '</div>'
        f'<div class="filter-bar" data-filter-group="[data-project-card]" data-empty-id="projects-empty">{filter_btns}</div>'
        f'<div class="grid-3">{"".join(cards)}</div>'
        '<p id="projects-empty" class="notice-box" hidden>Nenhum projeto publicado corresponde a este filtro no momento.</p>'
        f'{cta}'
        '</div></section>'
    )


def _render_amazon_tech() -> str:
    topics = [
        "Monitoramento ambiental", "Estações meteorológicas", "Monitoramento de chuva",
        "Monitoramento de nível de água", "Monitoramento de umidade", "Agricultura inteligente",
        "Redes de sensores", "Monitoramento de qualidade do ar", "Reaproveitamento eletrônico",
        "Educação tecnológica",
    ]
    badges = "".join(f'<li class="badge badge-gold">{esc(t)}</li>' for t in topics)
    return (
        '<section class="section" aria-labelledby="amazon-tech-title">'
        '<div class="container">'
        '<div class="section-header">'
        '<p class="eyebrow"><svg width="16" height="16" aria-hidden="true"><use href="#icon-leaf"/></svg> TECNOLOGIA AMAZÔNICA</p>'
        '<h2 id="amazon-tech-title">A Amazônia também constrói tecnologia.</h2>'
        '<p class="lead">Possibilidades de pesquisa e experimentação aplicadas a contextos urbanos, ribeirinhos e amazônicos.</p>'
        '</div>'
        f'<ul class="badge-list">{badges}</ul>'
        '</div></section>'
    )


def _render_roadmap(depth: int, preview: bool) -> str:
    phases = [
        ("Fase 01", "Community Boot", ["Publicação do manifesto", "Formação da comunidade", "Cadastro de interessados", "Primeiros experimentos documentados"]),
        ("Fase 02", "Portable Lab", ["Laboratório itinerante", "Oficinas", "Encontros presenciais", "Parcerias para utilização de espaços"]),
        ("Fase 03", "Collective Hardware", ["Projetos coletivos", "Equipamentos compartilhados", "Discussão da governança", "Avaliação da formalização associativa"]),
        ("Fase 04", "AHC Headquarters", ["Laboratório permanente", "Bancadas de eletrônica", "Ferramentas compartilhadas", "Infraestrutura computacional e oficinas recorrentes"]),
    ]
    cards = []
    for num, name, items in phases:
        lis = "".join(f"<li>{esc(i)}</li>" for i in items)
        cards.append(f'<article class="card"><span class="card-num">{esc(num)}</span><h3>{esc(name)}</h3><ul>{lis}</ul></article>')
    return (
        '<section id="roadmap" class="section section-alt" aria-labelledby="roadmap-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">TRILHA DE EVOLUÇÃO</p>'
        '<h2 id="roadmap-title">Roadmap da comunidade</h2>'
        '<p class="lead">Evolução orientada por construção coletiva, sem datas artificiais ou metas financeiras fictícias.</p>'
        '</div>'
        f'<div class="grid-4">{"".join(cards)}</div>'
        '</div></section>'
    )


def _render_participation_model() -> str:
    tiers = [
        ("Comunidade", "Conhecimento aberto, documentação, experimentação e colaboração."),
        ("Associados", "Possibilidade futura de participação na organização, oficinas e utilização de equipamentos compartilhados."),
        ("Mantenedores", "Possibilidade futura de apoiar a sustentabilidade e aquisição de recursos para o laboratório."),
    ]
    cards = "".join(
        f'<article class="card{" card-featured" if t == "Associados" else ""}">'
        f'{"<span class=\"badge badge-gold\">Construção Coletiva</span>" if t == "Associados" else ""}'
        f'<h3>{esc(t)}</h3><p>{esc(d)}</p></article>'
        for t, d in tiers
    )
    return (
        '<section class="section" aria-labelledby="part-title">'
        '<div class="container">'
        '<div class="section-header section-header-center">'
        '<p class="eyebrow eyebrow-pill">VISÃO DE PARTICIPAÇÃO FUTURA</p>'
        '<h2 id="part-title">Modelo de participação</h2>'
        '<p class="lead">Sem preços, mensalidades ou pagamentos nesta fase: o modelo associativo será discutido coletivamente.</p>'
        '</div>'
        f'<div class="grid-3">{"".join(cards)}</div>'
        '</div></section>'
    )


def _render_diary_section(articles: list[dict], depth: int, preview: bool, is_home: bool = False) -> str:
    diario_url = route_href("diario", depth, preview)
    cats = ["todos", "Eletrônica", "MicroPython", "ESP32", "Arduino", "IoT", "Cultura hacker", "Reparo", "Experimentos", "Tecnologia amazônica"]
    filter_btns = "".join(
        f'<button type="button" class="filter-btn{" is-active" if c == "todos" else ""}" data-filter="{esc(c)}">'
        f'{"Todas" if c == "todos" else esc(c)}</button>'
        for c in cats
    )
    cards = []
    for a in articles:
        img = asset_href(a["cover"], depth, preview)
        href = route_href(f'diario/{a["slug"]}', depth, preview)
        cards.append(
            f'<article class="card" data-article-card data-tags="{esc(a["category"])}">'
            f'<img src="{esc(img)}" alt="{esc(a["cover_alt"])}" width="320" height="180" class="pixel-art">'
            f'<span class="badge badge-gold">{esc(a["category"])}</span>'
            f'<h3>{esc(a["title"])}</h3>'
            f'<p>{esc(a["summary"])}</p>'
            f'<p style="font-size:.82rem;color:var(--color-text-secondary)">{esc(a["author"])} · {esc(a["updated_at"])}</p>'
            f'<a class="btn btn-secondary btn-sm" href="{esc(href)}">Ler registro</a>'
            '</article>'
        )
    cta = f'<div class="btn-row"><a class="btn btn-secondary" href="{esc(diario_url)}">Ver diário completo</a></div>' if is_home else ""
    filter_bar = "" if is_home else f'<div class="filter-bar" data-filter-group="[data-article-card]" data-empty-id="articles-empty">{filter_btns}</div>'
    return (
        '<section id="diario" class="section section-alt" aria-labelledby="diario-title">'
        '<div class="container">'
        '<div class="section-header">'
        '<p class="eyebrow"><svg width="16" height="16" aria-hidden="true"><use href="#icon-book"/></svg> DIÁRIO DE LABORATÓRIO</p>'
        '<h2 id="diario-title">Experimentos e aprendizados da comunidade</h2>'
        '<p class="lead">Publicações reais documentadas pela comunidade, sem métricas ou comentários fictícios.</p>'
        '</div>'
        f'{filter_bar}'
        f'<div class="grid-3">{"".join(cards)}</div>'
        '<p id="articles-empty" class="notice-box" hidden>Nenhum artigo publicado nesta categoria no momento.</p>'
        f'{cta}'
        '</div></section>'
    )


def _render_lab_vision(preview: bool) -> str:
    img = asset_href("assets/illustrations/lab-coletivo-conceitual.svg", 0, preview)
    return (
        '<section class="section" aria-labelledby="visao-lab-title">'
        '<div class="container">'
        '<div class="section-header">'
        '<p class="eyebrow">VISÃO DE LONGO PRAZO</p>'
        '<h2 id="visao-lab-title">Um laboratório construído por todos.</h2>'
        '<p class="lead">Projeção de espaço coletivo com bancadas, osciloscópios, multímetros, estações de solda, fontes, impressoras 3D e componentes compartilhados.</p>'
        '</div>'
        '<figure class="card">'
        f'<img src="{esc(img)}" alt="Representação conceitual em pixel art do futuro laboratório coletivo AHC" width="900" height="400" class="pixel-art">'
        '<figcaption class="notice-box"><strong>Representação conceitual:</strong> esta ilustração representa nossa visão futura de laboratório coletivo. A infraestrutura física ainda não existe na fase atual.</figcaption>'
        '</figure>'
        '</div></section>'
    )


def _render_partners_section(preview: bool) -> str:
    contact_url = route_href("contato", 0, preview)
    return (
        '<section id="parcerias" class="section" aria-labelledby="partners-title">'
        '<div class="container grid-2" style="align-items:center">'
        '<div>'
        '<p class="eyebrow">PARCERIAS E APOIO</p>'
        '<h2 id="partners-title">Construa essa rede conosco</h2>'
        '<p class="lead">Universidades, institutos federais, escolas técnicas, empresas de tecnologia, laboratórios, coworkings, profissionais e comunidades de software livre podem apoiar o surgimento do AHC.</p>'
        '<p>Possibilidades de apoio: disponibilização de espaços para encontros, compartilhamento de equipamentos, realização de oficinas, apoio educacional e projetos conjuntos. <em>Nenhum parceiro institucional é listado sem confirmação formal.</em></p>'
        f'<div class="btn-row"><a class="btn btn-primary" href="{esc(contact_url)}">Quero apoiar o Açaí Hacker Club.</a></div>'
        '</div>'
        '<div class="card card-elevated">'
        '<h3>Quem pode apoiar</h3>'
        '<ul class="badge-list">'
        '<li class="badge">Universidades</li><li class="badge">Institutos federais</li>'
        '<li class="badge">Escolas técnicas</li><li class="badge">Empresas de tecnologia</li>'
        '<li class="badge">Laboratórios</li><li class="badge">Coworkings</li>'
        '<li class="badge">Profissionais</li><li class="badge">Comunidades de software livre</li>'
        '</ul>'
        '</div></div></section>'
    )


def _render_faq() -> str:
    faqs = load_json_if_exists("data/faq.json")
    items = "".join(
        f'<details><summary>{esc(item["q"])}</summary><p>{esc(item["a"])}</p></details>'
        for item in faqs
    )
    return (
        '<section id="faq" class="section section-alt" aria-labelledby="faq-title">'
        '<div class="container grid-2" style="align-items:start">'
        '<div>'
        '<p class="eyebrow eyebrow-pill">PERGUNTAS FREQUENTES</p>'
        '<h2 id="faq-title">Dúvidas sobre a fase atual</h2>'
        '<p class="lead">Respostas diretas sobre como funciona a comunidade em formação, participação e próximos passos.</p>'
        '</div>'
        f'<div class="faq-list">{items}</div>'
        '</div></section>'
    )


def _render_cta_final(preview: bool) -> str:
    night_bg = asset_href("assets/illustrations/belem-night.svg", 0, preview)
    projetos_url = route_href("projetos", 0, preview)
    contact_url = route_href("contato", 0, preview)
    return (
        '<section class="cta-night" aria-labelledby="cta-final-title">'
        '<div class="container"><div class="cta-banner">'
        f'<div class="cta-night-bg"><img src="{esc(night_bg)}" alt="" class="pixel-art"></div>'
        '<div class="cta-night-inner">'
        '<p class="eyebrow eyebrow-pill">DO PARÁ PARA O MUNDO</p>'
        '<h2 id="cta-final-title">O próximo experimento começa com você.</h2>'
        '<p class="lead">Ajude a construir uma comunidade onde eletrônica, curiosidade e conhecimento compartilhado se transformam em tecnologia.</p>'
        '<div class="btn-row btn-row-center">'
        f'<a class="btn btn-primary" href="{esc(contact_url)}">Entre em contato</a>'
        f'<a class="btn btn-secondary" href="{esc(projetos_url)}">Explore nossos projetos</a>'
        '</div></div></div></div></section>'
    )


def build_all_pages(out_dir: pathlib.Path, preview: bool = False) -> list[str]:
    """Gera todas as páginas do site e retorna URLs canônicas indexáveis."""
    urls: list[str] = []

    labs = load_json_if_exists("data/labs.json", validate_lab_record)
    projects = load_json_if_exists("data/projects.json", validate_project_record)
    articles = load_json_if_exists("data/articles.json", validate_article_record)

    home_body = (
        _render_hero(preview)
        + _render_hardware_lab(preview)
        + _render_ecosystem()
        + _render_manifesto_summary(preview)
        + _render_principles()
        + _render_labs_section(labs, 0, preview)
        + _render_projects_catalog(projects, 0, preview, is_home=True)
        + _render_amazon_tech()
        + _render_roadmap(0, preview)
        + _render_lab_vision(preview)
        + _render_participation_model()
        + _render_diary_section(articles, 0, preview, is_home=True)
        + _render_partners_section(preview)
        + _render_faq()
        + _render_cta_final(preview)
    )
    home_html = render_page(
        title="Açaí Hacker Club — Cultivando a curiosidade, construindo o futuro",
        description="Comunidade independente dedicada à cultura hacker, eletrônica, MicroPython, ESP32, Arduino e hardware aberto na Amazônia.",
        body_html=home_body,
        current_slug="home",
        canonical_path="/",
        depth=0,
        preview=preview,
        page_type="WebSite",
        extra_scripts=["assets/hardware-lab.js"],
    )
    (out_dir / "index.html").write_text(home_html, encoding="utf-8")
    urls.append("/")

    # /manifesto/
    manifesto_body = (
        '<section class="section"><div class="container">'
        '<p class="eyebrow">MANIFESTO OFICIAL</p>'
        '<h1>Cultivando a curiosidade, construindo o futuro.</h1>'
        + load_fragment("content/pages/manifesto.html")
        + '</div></section>'
    )
    manifesto_dir = out_dir / "manifesto"
    manifesto_dir.mkdir(parents=True, exist_ok=True)
    (manifesto_dir / "index.html").write_text(
        render_page(
            title="Manifesto Oficial",
            description="Manifesto do Açaí Hacker Club: propósito comunitário, cultura hacker e hardware aberto na Amazônia.",
            body_html=manifesto_body,
            current_slug="manifesto",
            canonical_path="/manifesto/",
            depth=1,
            preview=preview,
            page_type="Article",
        ),
        encoding="utf-8",
    )
    urls.append("/manifesto/")

    # /laboratorios/
    labs_dir = out_dir / "laboratorios"
    labs_dir.mkdir(parents=True, exist_ok=True)
    (labs_dir / "index.html").write_text(
        render_page(
            title="Áreas de Experimentação",
            description="Trilhas temáticas propostas pelo Açaí Hacker Club: Eletrônica, ESP32, MicroPython, Arduino, IoT e ReHack.",
            body_html=_render_labs_section(labs, 1, preview),
            current_slug="laboratorios",
            canonical_path="/laboratorios/",
            depth=1,
            preview=preview,
            page_type="CollectionPage",
        ),
        encoding="utf-8",
    )
    urls.append("/laboratorios/")

    # /projetos/
    proj_dir = out_dir / "projetos"
    proj_dir.mkdir(parents=True, exist_ok=True)
    (proj_dir / "index.html").write_text(
        render_page(
            title="Catálogo de Projetos",
            description="Catálogo educacional de projetos de eletrônica, ESP32, MicroPython, Arduino e IoT.",
            body_html=_render_projects_catalog(projects, 1, preview, is_home=False),
            current_slug="projetos",
            canonical_path="/projetos/",
            depth=1,
            preview=preview,
            page_type="CollectionPage",
        ),
        encoding="utf-8",
    )
    urls.append("/projetos/")

    # /projetos/<slug>/
    toc_items = [
        ("visao-geral", "1. Visão geral"), ("objetivo", "2. Objetivo"),
        ("conhecimentos", "3. Conhecimentos necessários"), ("materiais", "4. Lista de materiais"),
        ("aquisicao", "5. Links para aquisição"), ("diagrama", "6. Diagrama eletrônico"),
        ("pinagem", "7. Pinagem"), ("ambiente", "8. Preparação do ambiente"),
        ("firmware", "9. Instalação do firmware"), ("codigo", "10. Código-fonte"),
        ("montagem", "11. Montagem"), ("testes", "12. Testes"),
        ("resultados", "13. Resultados"), ("problemas", "14. Problemas conhecidos"),
        ("melhorias", "15. Melhorias futuras"),
    ]
    toc_html = "".join(f'<li><a href="#{aid}">{esc(label)}</a></li>' for aid, label in toc_items)
    for p in projects:
        p_dir = proj_dir / p["slug"]
        p_dir.mkdir(parents=True, exist_ok=True)
        warnings_html = "".join(f"<li>{esc(w)}</li>" for w in p["electrical_warnings"])
        doc_body = (
            '<section class="section"><div class="container">'
            f'<p class="eyebrow">DOCUMENTAÇÃO TÉCNICA · {esc(p["level"].upper())}</p>'
            f'<h1>{esc(p["title"])}</h1>'
            f'<p class="lead">{esc(p["summary"])}</p>'
            f'<div class="notice-box notice-warn" role="note"><strong>Segurança elétrica e placa ({esc(p["board_compatibility"])}):</strong><ul>{warnings_html}</ul></div>'
            '<div class="docs-layout" style="margin-top:28px">'
            f'<aside class="docs-toc" aria-label="Índice da documentação"><h3>Índice</h3><ol>{toc_html}</ol></aside>'
            f'<div>{load_fragment(p["content_file"])}</div>'
            '</div></div></section>'
        )
        (p_dir / "index.html").write_text(
            render_page(
                title=p["title"],
                description=p["summary"],
                body_html=doc_body,
                current_slug="projetos",
                canonical_path=f'/projetos/{p["slug"]}/',
                depth=2,
                preview=preview,
                page_type="TechArticle",
            ),
            encoding="utf-8",
        )
        urls.append(f'/projetos/{p["slug"]}/')

    # /diario/ e /diario/<slug>/
    diario_dir = out_dir / "diario"
    diario_dir.mkdir(parents=True, exist_ok=True)
    (diario_dir / "index.html").write_text(
        render_page(
            title="Diário de Laboratório",
            description="Registros de experimentos, cultura hacker e tecnologia amazônica do Açaí Hacker Club.",
            body_html=_render_diary_section(articles, 1, preview, is_home=False),
            current_slug="diario",
            canonical_path="/diario/",
            depth=1,
            preview=preview,
            page_type="Blog",
        ),
        encoding="utf-8",
    )
    urls.append("/diario/")

    for a in articles:
        a_dir = diario_dir / a["slug"]
        a_dir.mkdir(parents=True, exist_ok=True)
        refs = "".join(f'<li><a href="{esc(r)}">{esc(r)}</a></li>' for r in a["references"])
        a_body = (
            '<section class="section"><div class="container">'
            f'<p class="eyebrow">{esc(a["category"].upper())} · {esc(a["updated_at"])}</p>'
            f'<h1>{esc(a["title"])}</h1>'
            f'<p class="lead">Por {esc(a["author"])}</p>'
            f'{load_fragment(a["content_file"])}'
            f'<aside class="notice-box" style="margin-top:24px"><strong>Referências:</strong><ul>{refs}</ul></aside>'
            '</div></section>'
        )
        (a_dir / "index.html").write_text(
            render_page(
                title=a["title"],
                description=a["summary"],
                body_html=a_body,
                current_slug="diario",
                canonical_path=f'/diario/{a["slug"]}/',
                depth=2,
                preview=preview,
                page_type="BlogPosting",
            ),
            encoding="utf-8",
        )
        urls.append(f'/diario/{a["slug"]}/')

    # /roadmap/ e páginas institucionais
    static_pages = [
        ("roadmap", "Roadmap da Comunidade", "Fases de evolução comunitária do Açaí Hacker Club.", "WebPage", _render_roadmap(1, preview)),
        ("sobre", "Sobre o Açaí Hacker Club", "Conheça a iniciativa independente Açaí Hacker Club em Belém, Pará.", "AboutPage", ""),
        ("codigo-de-conduta", "Código de Conduta", "Compromissos de convivência, respeito e segurança na comunidade AHC.", "WebPage", ""),
        ("politica-de-privacidade", "Política de Privacidade", "Tratamento de dados pessoais conforme a LGPD no Açaí Hacker Club.", "WebPage", ""),
        ("contato", "Contato e Parcerias", "Canais de contato para participação, oficinas e apoio ao Açaí Hacker Club.", "ContactPage", ""),
    ]
    for slug, title, desc, ptype, extra_html in static_pages:
        p_dir = out_dir / slug
        p_dir.mkdir(parents=True, exist_ok=True)
        frag = load_fragment(f"content/pages/{slug}.html")
        body = (
            '<section class="section"><div class="container">'
            f'<p class="eyebrow">INSTITUCIONAL</p><h1>{esc(title)}</h1>{frag}'
            f'</div></section>{extra_html}'
        )
        (p_dir / "index.html").write_text(
            render_page(
                title=title,
                description=desc,
                body_html=body,
                current_slug=slug,
                canonical_path=f"/{slug}/",
                depth=1,
                preview=preview,
                page_type=ptype,
            ),
            encoding="utf-8",
        )
        urls.append(f"/{slug}/")

    # /404.html
    home_href = route_href("home", 0, preview)
    not_found = render_page(
        title="Página não encontrada (404)",
        description="O endereço solicitado não foi encontrado no Açaí Hacker Club.",
        body_html=(
            '<section class="section"><div class="container">'
            '<h1>404 — Página não encontrada</h1>'
            '<p class="lead">Este circuito não levou a nenhuma página conhecida.</p>'
            f'<p><a class="btn btn-primary" href="{esc(home_href)}">Voltar para o início</a></p>'
            '</div></section>'
        ),
        current_slug="404",
        canonical_path="/404.html",
        depth=0,
        preview=preview,
        noindex=True,
    )
    (out_dir / "404.html").write_text(not_found, encoding="utf-8")
    return urls
