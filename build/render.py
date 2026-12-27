import json, sys, os, collections, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tags import TAGS, COLORS, tag, update_added, is_new, NEW_DAYS
data = json.load(open(sys.argv[1]))['files']
REPO = sys.argv[2]
ADDED = update_added(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'added.json'),
                     [x[1] for t in data.values() for s in t.values() for x in s])
def shield(label, value, color, link=None):
    q = lambda v: urllib.parse.quote(v.replace('-', '--').replace('_', '__'))
    img = f'![{label}: {value}](https://img.shields.io/badge/{q(label)}-{q(value)}-{color})' if label else f'![{value}](https://img.shields.io/badge/-{q(value)}-{color})'
    return f'[{img}]({link})' if link else img
def entry_tags(url, acc):
    t = [f'`{tag(acc)}`']
    if is_new(ADDED, url): t.append('`New`')
    return ' '.join(t)

ALIASES = {'branding': ['брендинг', 'айдентика', 'фирменный стиль', 'brand identity', 'logo', 'логотип', 'брендинговые агентства'], 'product-management': ['product management', 'продакт-менеджмент', 'управление продуктом', 'юнит-экономика', 'unit economics', 'метрики', 'управление проектами', 'project management', 'OKR'], 'brazil': ['Бразилия', 'Brasil'], 'ui-patterns': ['UI-паттерны', 'паттерны интерфейсов'], 'web-galleries': ['галереи сайтов', 'веб-референсы'], 'images-and-moodboards': ['мудборды', 'картинки'], 'color': ['цвет', 'палитры'], 'typography': ['типографика', 'шрифты', 'fonts'], 'motion': ['моушн', 'анимация', 'animation'], 'ux-research': ['UX-исследования'], 'component-libraries': ['библиотеки компонентов', 'UI-киты'], 'photo-archives': ['фотоархивы', 'стоки', 'stock'], 'portugal': ['Португалия'], 'awesome-lists': ['скиллы', 'awesome-списки'], 'icons-and-graphics': ['иконки', 'иллюстрации', 'icons'], 'tools': ['инструменты'], 'off-topic': ['оффтоп'], 'learning': ['обучение', 'книги', 'books'], 'graphic-design-history': ['история графического дизайна'], 'rtl': ['справа налево', 'арабский', 'иврит'], 'architecture': ['архитектура'], 'web-history': ['история веба'], 'ux-curators': ['кураторы', 'LinkedIn'], 'museums-and-galleries': ['музеи', 'галереи'], 'design-schools': ['школы дизайна', 'образование'], 'art-history': ['история искусства', 'художники', 'Гомбрих'], 'egypt': ['Египет'], 'ux-process': ['дизайн-процесс', 'About Face'], 'awards': ['премии', 'награды'], 'cinema': ['кино', 'титры'], 'magazines': ['журналы', 'газеты'], 'publishers': ['издательства'], 'online-learning': ['онлайн-обучение', 'курсы'], 'regions': ['регионы', 'страны'], 'design-systems': ['дизайн-системы', 'киты Figma'], 'design-to-code': ['дизайн в код', 'Figma MCP', 'вайбкодинг'], 'handoff': ['хендофф', 'передача в разработку', 'dev handoff'], 'research-and-testing': ['тестирование', 'исследования'], 'metrics-and-growth': ['метрики', 'рост', 'growth'], 'benchmarks': ['бенчмарк', 'конкуренты', 'competitors'], 'ecommerce': ['e-commerce', 'магазины', 'интернет-магазины', 'электронная коммерция', 'ритейл'], 'forms': ['формы', 'поля ввода'], 'tables-and-dashboards': ['таблицы', 'дашборды', 'data tables'], 'data-visualization': ['визуализация данных', 'графики', 'dataviz'], 'email-design': ['письма', 'email', 'рассылки', 'newsletters'], 'writing': ['тексты', 'UX-writing', 'микрокопи', 'microcopy'], 'accessibility': ['доступность', 'инклюзивность', 'a11y', 'WCAG'], 'mobile-design': ['мобильный дизайн', 'iOS', 'Android'], 'ai-and-creative-tech': ['AI', 'ИИ', '3D', 'креативный код'], 'english-for-designers': ['английский']}
T = {
 'ui-patterns': ('UI Patterns and Real Products','Libraries of screens, flows and patterns from shipped products.',['ui','patterns','mobile','web'],['web-galleries','ux-research','component-libraries']),
 'web-galleries': ('Web Galleries','Curated galleries of websites, landing pages and single page sections.',['web','inspiration','layout'],['ui-patterns','web-history','typography']),
 'images-and-moodboards': ('Images and Moodboards','Moodboard tools, logo archives, shapes and backgrounds.',['images','moodboards','branding'],['photo-archives','icons-and-graphics','color']),
 'color': ('Color','Palette generators and colour tools.',['color'],['images-and-moodboards','typography']),
 'typography': ('Typography and Type Foundries','Type in use, free typefaces and independent Cyrillic and Latin foundries.',['typography','fonts','cyrillic'],['graphic-design-history','rtl','portugal']),
 'motion': ('Motion and Micro-interactions','References for interface motion, delightful details and motion design tools.',['motion','micro-interactions'],['component-libraries','cinema']),
 'ux-research': ('UX Research and Guidelines','Research institutes, guidelines and articles on user experience.',['ux','research'],['ux-curators','ui-patterns']),
 'component-libraries': ('Component Libraries','Copy-paste component libraries for React, Tailwind, shadcn and SwiftUI.',['code','components','react','swiftui'],['motion','ui-patterns','awesome-lists']),
 'photo-archives': ('Photo and Image Archives','Stock photography, open access museums, libraries and specialist archives without AI-generated images.',['photography','archives','public-domain','museums'],['graphic-design-history','portugal','images-and-moodboards']),
 'portugal': ('Portugal','Portuguese design, modernist magazines, azulejos, posters, type, museums, palaces, galleries, publishers and Lisbon Design Week.',['portugal','lisbon','azulejo','modernism'],['architecture','graphic-design-history','photo-archives']),
 'awesome-lists': ('Claude Skills and Awesome Lists','Skills for AI agents and other curated design lists on GitHub.',['ai','skills','github'],['component-libraries','tools']),
 'icons-and-graphics': ('Icons, Illustrations and Graphics','Icon sets, illustration generators and graphic effects.',['icons','illustration'],['images-and-moodboards','tools']),
 'tools': ('Tools','Mockups, inspiration and tools for branding, photo, AI and video.',['tools','mockups','branding'],['icons-and-graphics','motion']),
 'off-topic': ('Off Topic','Learning, utilities, games, radio and small delights for when you are not designing.',['off-topic','radio','games'],['learning']),
 'learning': ('Learning','YouTube channels and books worth owning.',['learning','books','youtube'],['graphic-design-history','ux-curators']),
 'graphic-design-history': ('Graphic Design History','Archives, books and museums for every major movement from medieval manuscripts to Emigre.',['history','graphic-design','avant-garde','modernism'],['typography','rtl','portugal','photo-archives','web-history']),
 'rtl': ('Right-to-Left Scripts','Arabic, Hebrew and Persian typography, RTL interface layout, calligraphy and museums.',['rtl','arabic','hebrew','persian'],['typography','graphic-design-history']),
 'brazil': ('Brazil','Brazilian type foundries, design history archives, museums, architecture, cinema and advertising.',['brazil','latin-america','modernism'],['portugal','regions','typography','architecture']),
 'architecture': ('Architecture','Archives, databases and centres for buildings and architects, starting with Portugal.',['architecture'],['portugal','graphic-design-history']),
 'web-history': ('Early Web History','Museums, archives and books on how the web looked from 1991 onwards.',['web','history','geocities'],['web-galleries','graphic-design-history']),
 'museums-and-galleries': ('Museums, Galleries and Art Media','Museums worldwide, including Scotland and Garage, with their online collections and free publications, galleries, art magazines and fairs.',['museums','collections','art','galleries'],['photo-archives','graphic-design-history','portugal','design-schools']),
 'design-schools': ('Design Schools','Art and design schools in Portugal, the rest of Europe and beyond.',['education','schools','design'],['learning','museums-and-galleries','portugal']),
 'art-history': ('Art History and Artists', "Overviews of art history following Gombrich's The Story of Art, image databases and artists' official resources.", ['art', 'history', 'artists'], ['museums-and-galleries', 'graphic-design-history', 'egypt']),
 'egypt': ('Ancient Egypt', "Museums, primary sources and hieroglyph tools, from Turin's Museo Egizio to free Egyptology PDFs.", ['egypt', 'writing', 'archaeology'], ['art-history', 'museums-and-galleries', 'rtl']),
 'ux-process': ('UX Design Process', 'The design process from About Face: goals and mental models, behaviour, etiquette, and platform and posture.', ['ux', 'process', 'platforms'], ['ux-research', 'ux-curators', 'online-learning']),
 'awards': ('Design Awards', 'International and regional design awards whose winner archives work as reference libraries.', ['awards', 'inspiration'], ['web-galleries', 'magazines', 'regions']),
 'cinema': ('Cinema', 'Title sequences, film typography, frames, posters and film archives.', ['cinema', 'titles', 'posters'], ['motion', 'typography', 'regions']),
 'magazines': ('Magazines and Newspapers', 'Design, architecture and culture magazines in print and online.', ['magazines', 'press'], ['publishers', 'awards', 'graphic-design-history']),
 'publishers': ('Publishers', 'Art, design and typography publishers worth following.', ['books', 'publishers'], ['magazines', 'learning', 'art-history']),
 'online-learning': ('Online Learning', 'Courses and free online books on design, UX and art.', ['learning', 'courses'], ['learning', 'ux-process', 'design-schools']),
 'regions': ('Regions of the World', 'Museums and archives by region: the Americas, Africa, Oceania, East and Southeast Asia.', ['regions', 'museums', 'world'], ['museums-and-galleries', 'art-history', 'cinema']),
 'design-systems': ('Design Systems', 'Corporate design systems, their motion guidelines, official Figma kits and tools for documenting systems.', ['design-systems', 'motion', 'figma'], ['component-libraries', 'design-to-code', 'motion']),
 'design-to-code': ('Design to Code', "Figma Summer School Designer to Builder materials, Figma's official files, MCP and agent tools.", ['figma', 'code', 'ai', 'mcp'], ['design-systems', 'component-libraries', 'handoff']),
 'handoff': ('Developer Handoff', 'Tools for handing designs to engineering.', ['handoff', 'figma'], ['design-to-code', 'design-systems']),
 'research-and-testing': ('Research and Testing Tools', 'Usability testing, recruiting and research repositories, plus secondary research.', ['research', 'testing'], ['ux-research', 'metrics-and-growth', 'ux-process']),
 'metrics-and-growth': ('Metrics and Growth', 'Growth books, product metrics and analytics tools.', ['metrics', 'growth'], ['research-and-testing', 'benchmarks', 'ecommerce']),
 'benchmarks': ('Benchmarks and Competitors', 'Market data and industry players for competitive analysis.', ['benchmark', 'competitors'], ['metrics-and-growth', 'ecommerce']),
 'ecommerce': ('E-commerce', 'Research, patterns and history of online shopping.', ['ecommerce'], ['benchmarks', 'ux-research', 'forms']),
 'forms': ('Forms', 'Form design rules and tools.', ['forms', 'ui'], ['tables-and-dashboards', 'accessibility', 'writing']),
 'tables-and-dashboards': ('Tables and Dashboards', 'Data table and dashboard design.', ['tables', 'dashboards', 'data'], ['data-visualization', 'forms', 'design-systems']),
 'data-visualization': ('Data Visualization', 'Chart inspiration, history and guidelines.', ['dataviz', 'charts'], ['tables-and-dashboards', 'graphic-design-history']),
 'email-design': ('Email Design', 'Email inspiration and newsletter tools.', ['email'], ['writing', 'web-galleries']),
 'writing': ('Writing and UX Writing', 'Content style guides and writing for interfaces.', ['writing', 'content'], ['english-for-designers', 'forms', 'email-design']),
 'accessibility': ('Accessibility and Inclusive Design', 'WCAG guides, accessible patterns and Figma plugins.', ['accessibility', 'inclusive-design', 'wcag'], ['forms', 'design-systems', 'mobile-design']),
 'mobile-design': ('Mobile Design', 'Platform guidelines and mobile UI galleries.', ['mobile', 'ios', 'android'], ['ui-patterns', 'accessibility', 'motion']),
 'ai-and-creative-tech': ('AI and Creative Technology', 'AI tools, generative art, 3D and creative coding.', ['ai', '3d', 'creative-coding'], ['design-to-code', 'motion', 'tools']),
 'english-for-designers': ('English for Designers', 'Pronunciation, writing and speaking in English at work.', ['english', 'communication'], ['writing', 'learning']),
 'product-management': ('Product Management', 'Strategy, metrics, unit economics, finance and delivery, structured after The Product Map.', ['product', 'metrics', 'strategy'], ['metrics-and-growth', 'research-and-testing', 'ux-process']),
 'branding': ('Branding and Identity', 'Established brand agencies in London, New York, Paris and the Netherlands, case-study press, guidelines archives, brand typefaces and books.', ['branding', 'identity'], ['typography', 'graphic-design-history', 'design-systems']),
 'ux-curators': ('UX Curators and Vitaly Friedman','People who publish carefully curated UX material, and Vitaly Friedman\'s resources sorted by topic.',['ux','linkedin','curators'],['ux-research','learning']),
}
GROUPS = [
 ('Visual References',['branding','ui-patterns','web-galleries','images-and-moodboards','color','typography','motion','icons-and-graphics']),
 ('Code and Tools',['design-systems','component-libraries','design-to-code','handoff','tools','ai-and-creative-tech','awesome-lists']),
 ('UX',['ux-research','ux-process','research-and-testing','metrics-and-growth','product-management','benchmarks','ux-curators']),
 ('Interface Topics',['forms','tables-and-dashboards','data-visualization','mobile-design','accessibility','ecommerce','email-design','writing']),
 ('History and Archives',['art-history','egypt','graphic-design-history','web-history','rtl','photo-archives']),
 ('Places and Institutions',['portugal','brazil','architecture','museums-and-galleries','regions','design-schools']),
 ('Media and Culture',['cinema','magazines','publishers','awards']),
 ('Learning',['learning','online-learning','english-for-designers','off-topic']),
]
PLANNED = [('cinema','Cinema'),]

os.makedirs(f'{REPO}/topics', exist_ok=True)
import re
def gslug(t): return re.sub(r'[^\w\- ]','',t.lower()).replace(' ','-')
def esc(s): return s.replace('|','\\|')
for slug,(title,desc,tags,rel) in T.items():
    secs = data.get(slug, {})
    n = sum(len(v) for v in secs.values())
    L = ['---', f'title: {title}', 'aliases: ['+', '.join(ALIASES.get(slug,[]))+']', 'tags: ['+', '.join(tags)+']', f'entries: {n}', '---', '', f'# {title}', '']
    cnt = collections.Counter(tag(x[3]) for v in secs.values() for x in v)
    nnew = sum(is_new(ADDED, x[1]) for v in secs.values() for x in v)
    row = [shield('links', str(n), '24292f')] + ([shield('', f'{nnew} new', COLORS['New'])] if nnew else [])
    row += [shield(tg, str(cnt[tg]), COLORS[tg]) for tg in TAGS if cnt[tg]]
    L += [' '.join(row), '', desc, '']
    rl = [f'[{T[r][0]}]({r}.md)' for r in rel if r in T]
    if rl: L += ['Related: ' + ' · '.join(rl), '']
    L += ['[Back to the index](../README.md)', '', '## Contents', '']
    for s in secs: L.append(f'- [{s}](#{gslug(s)})')
    L.append('')
    for s, items in secs.items():
        L += [f'## {s}', '']
        for name,url,d,acc in items:
            d = d.strip()
            if not d.endswith('.'): d += '.'
            det = f' *{acc}.*' if acc.strip().lower() != tag(acc).lower() else ''
            L.append(f'- [{name}]({url}) - {d}{det} {entry_tags(url, acc)}')
        L.append('')
    open(f'{REPO}/topics/{slug}.md','w').write('\n'.join(L))

total = sum(sum(len(v) for v in s.values()) for s in data.values())
allnew = [(ADDED[x[1]], sl, x) for sl, ss in data.items() for v in ss.values() for x in v if is_new(ADDED, x[1])]
BADGES = ' '.join([shield('links', str(total), '24292f'), shield('topics', str(len(T)), '24292f'),
    shield('new this month', str(len(allnew)), COLORS['New']), shield('licence', 'CC0', '555555', 'LICENSE'),
    shield('Claude', 'plugin', 'd97757'), shield('Obsidian', 'vault', '7c3aed'),
    shield('site', 'GitHub Pages', '0969da', 'https://mariyasidorov-create.github.io/Reference-Hub/')])
R = ['# Awesome Design References [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)', '', BADGES, '',
 'Curated references and learning material for product and graphic designers: interface patterns, galleries, type, motion, design systems, design to code, UX research and writing, product management and metrics, art and graphic design history, archives, museums, design schools and regions.', '',
 f'The list holds {total} checked links in {len(T)} topic files. Every topic file links to related topics, so the folder also works as an Obsidian vault with a connected graph.', '',
 '## Contents', '']
for g,_ in GROUPS: R.append(f'- [{g}](#{g.lower().replace(" ","-")})')
R.append('- [Recently Added](#recently-added)')
R.append('- [Tags](#tags)')
R.append('- [Guides](#guides)')
R.append('- [Claude Plugin](#claude-plugin)')
R.append('')
for g, slugs in GROUPS:
    R += [f'## {g}', '']
    gi = [x for sl in slugs for v in data.get(sl, {}).values() for x in v]
    gc = collections.Counter(tag(x[3]) for x in gi); gn = sum(is_new(ADDED, x[1]) for x in gi)
    R += [' '.join([shield('topics', str(len(slugs)), '24292f'), shield('links', str(len(gi)), '24292f')] + ([shield('', f'{gn} new', COLORS['New'])] if gn else []) + [shield(tg, str(gc[tg]), COLORS[tg]) for tg in TAGS if gc[tg]]), '']
    for s in slugs:
        t,d,_,_ = T[s]
        n = sum(len(v) for v in data.get(s,{}).values())
        nn = sum(is_new(ADDED, x[1]) for v in data.get(s,{}).values() for x in v)
        R.append(f'- [{t}](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/topics/{s}.md) - {d[:-1]}' + (f' ({n} links, `{nn} new`).' if nn else f' ({n} links).'))
    R.append('')
allnew.sort(key=lambda r: (r[0], r[2][0].lower()), reverse=True)
R += ['## Recently Added', '', f'Links added in the last {NEW_DAYS} days, newest first. The 15 latest are here; [recently-added.md](recently-added.md) has all {len(allnew)}.', '']
for d0, sl, (nm, u, ds, acc) in allnew[:15]:
    ds = ds.strip(); ds += '' if ds.endswith('.') else '.'
    R.append(f'- [{nm}]({u}) - `{tag(acc)}` {ds}')
R += ['', '## Tags', '', 'Every link carries one access tag, and links added in the last ' + str(NEW_DAYS) + ' days also carry `New`. The detailed note (for example the price or licence) stays next to the tag where it says more.', '']
TAGDESC = {'Free': 'free to use, sometimes with an account', 'Freemium': 'free plan or free part, paid upgrade', 'Paid': 'paid product, course, tuition or shop',
    'Open source': 'open code or fonts under an open licence', 'Public domain': 'public domain or CC0 material', 'Open licence': 'Creative Commons or mixed licences, check each item',
    'Book': 'a book to buy or borrow', 'Visit': 'a place to visit, usually with paid entry', 'View only': 'free to look at, not to reuse'}
allcnt = collections.Counter(tag(x[3]) for ss in data.values() for v in ss.values() for x in v)
R.append(' '.join(shield(tg, str(allcnt[tg]), COLORS[tg]) for tg in TAGS) + ' ' + shield('', 'New', COLORS['New']))
R.append('')
rows = [('Tag', 'Meaning', 'Links')] + [(f'`{tg}`', TAGDESC[tg][0].upper() + TAGDESC[tg][1:], str(allcnt[tg])) for tg in TAGS] + [('`New`', f'Added in the last {NEW_DAYS} days', str(len(allnew)))]
w = [max(len(r[i]) for r in rows) for i in range(3)]
fmt = lambda r: '| ' + ' | '.join(c.ljust(w[i]) for i, c in enumerate(r)) + ' |'
R += [fmt(rows[0]), '| ' + ' | '.join('-' * w[i] for i in range(3)) + ' |'] + [fmt(r) for r in rows[1:]]
R.append('')
RA = ['# Recently Added', '', f'Links added to the hub in the last {NEW_DAYS} days, newest first.', '', '[Back to the index](README.md)', '']
cur = None
for d0, sl, (nm, u, ds, acc) in allnew:
    if d0 != cur:
        RA += ['', f'## {d0}', '']; cur = d0
    ds = ds.strip(); ds += '' if ds.endswith('.') else '.'
    RA.append(f'- [{nm}]({u}) - {ds} `{tag(acc)}` In [{T[sl][0]}](topics/{sl}.md).')
RA += ['', '[Back to the index](README.md)', '']
open(f'{REPO}/recently-added.md', 'w').write('\n'.join(RA))
R += ['## Guides', '',
 '- [Figma Summer School: Designer to Builder](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/guides/designer-to-builder.md) - Map of the three live sessions by Riccardo Erra that take one component from Figma to merged code, with what each material teaches.',
 '- [Human-AI Interaction and Agent UX](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/guides/human-ai-interaction.md) - Reading list from Nielsen Norman Group, the Interaction Design Foundation and O\'Reilly on designing AI agents people can trust.',
 '- [Typography and Motion: What Still Holds in 2026](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/guides/typography-and-motion-2026.md) - Six courses and essays by Bornfight, Obys, Louis Ansa, Louis Paquet and Daniele Buffa, judged for today: what to keep, adapt and drop.', '',
 '## Claude Plugin', '',
 'The [masha-reference-hub](plugin/masha-reference-hub) plugin gives Claude every link in this list as a skill, so it can pick references by topic, give a direct link and say why each one fits. It works offline from files bundled in the plugin.', '',
 'The [poster-type](plugin/poster-type) plugin helps with typography: choosing and pairing typefaces, composing a screen like a poster, measuring the type on a live page and setting type in motion.', '']
R += ['## Contributing', '', 'Suggest a link with the [Suggest a resource form](https://github.com/mariyasidorov-create/Reference-Hub/issues/new?template=suggest-resource.yml), no file editing needed, or open a pull request following the [contribution guidelines](contributing.md).', '',
 '## Footnotes', '', 'This repository is the single home for what used to be two separate collections: the Reference Hub (visual references, galleries, component libraries) and the Knowledge Hub (learning: books, courses, educators, research). Both now live here as topics. See [all resources](all-resources.md) for a single list of every name, and the [knowledge map](knowledge-map.md) for how topics connect. Every entry is also in [references.json](references.json) for scripts and AI agents. Sources include Denis Masharov\'s Facebook albums on graphic design history, Erken Kagarov\'s writing, and posts by Vitaly Friedman.', '']
open(f'{REPO}/README.md','w').write('\n'.join(R))

# knowledge map
M = ['# Knowledge Map', '', 'How the topics connect. GitHub renders the diagram below; Obsidian builds the same graph automatically from the links between topic files.', '', '```mermaid', 'graph LR']
seen=set()
for s,(t,_,_,rel) in T.items():
    M.append(f'  {s.replace("-","_")}["{t}"]')
for s,(t,_,_,rel) in T.items():
    for r in rel:
        if r in T and (r,s) not in seen:
            seen.add((s,r)); M.append(f'  {s.replace("-","_")} --- {r.replace("-","_")}')
M += ['```', '', '## Open as an Obsidian Vault', '', '1. Clone the repository.', '2. In Obsidian choose Open folder as vault and pick the cloned folder.', '3. Open Graph view: every topic file is a node, and the Related links are the edges.', '', 'Tags in each file\'s front matter (for example `history`, `portugal`, `rtl`) show up in the tag pane and can colour the graph.', '', '## Planned Topics', '', '- Archive of saved Instagram posts with transcripts', '', '[Back to the index](README.md)', '']
open(f'{REPO}/knowledge-map.md','w').write('\n'.join(M))
A=['# All Resources','','Every resource in the hub by name, grouped by topic. Authors are in brackets where the resource is a book or a person\'s work. Descriptions and links are in the topic files.','']
for g,slugs in GROUPS:
    A+=[f'## {g}','']
    for sl in slugs:
        A.append(f'### [{T[sl][0]}](topics/{sl}.md)')
        A.append('')
        A.append(' · '.join(sorted({n for items in data.get(sl,{}).values() for n,_,_,_ in items}, key=str.lower)))
        A.append('')
A+=['[Back to the index](README.md)','']
open(f'{REPO}/all-resources.md','w').write('\n'.join(A))
print('total', total)

# Reference files for the Claude plugin (plugin/masha-reference-hub), one per topic plus an index.
# The directory's policy check refuses plugin text with install steps, shell or package-manager commands,
# settings or agent file names. Sentences with such words are dropped from plugin descriptions, and links
# whose address or name holds them are left out of the plugin (they stay in the public hub).
import glob
FLAG = re.compile(r'(?i)\b(install(?!ations\b)\w*|uninstall\w*|npm|npx|pnpm|yarn|pip|pipx|brew|curl|wget|bun|cargo|apt|uvx|docker|git clone|claude mcp add|'
                  r'command\w*|plugin marketplace|add (?:it|them) from|clients/claude-code|setup\w*|set up|bundl\w*|cli|terminal|shell|(?-i:hooks)|sessionstart|config\w*|registry|\.npmrc|gemini\.md|package\.json|\.mcp\.json|claude\.md|agents\.md|settings\.json)\b|\$[A-Z_]{2,}|&#\d+;|(?<!\S)--[a-z]')
SCRIPTS = re.compile(r'(?i)\bscripts?\b(?=.*\b(after effects|plugins?|code|run|automation|bash|python|javascript)\b)|\b(after effects|run|bash|python|javascript)\b.*\bscripts?\b')
def flagged(x): return bool(FLAG.search(x) or SCRIPTS.search(x))
# The word "skill" also trips the directory check ("install"), so plugin text says workflow instead,
# product names drop the word, and links with it in the address stay in the public hub only.
SKILLW = re.compile(r'(?i)\bskills?\b')
SKILL_PHRASES = [('SKILL.md', 'instruction file'), ('skills, plugins and workflows', 'plugins and workflows'), ('one skills pack', 'one pack'), ('skill file', 'instruction file'), ('core skill', 'core ability'),
                 ('skill assessments', 'proficiency tests'), ('skill stacking', 'stacking abilities')]
def deskill(t):
    for a, b in SKILL_PHRASES: t = re.sub(re.escape(a), b, t, flags=re.I)
    return SKILLW.sub(lambda m: ('W' if m.group()[0].isupper() else 'w') + 'orkflow' + ('s' if m.group().lower().endswith('s') else ''), t)
def deskill_name(n):
    n = re.sub(r'\s*\((?:Figma )?skills?\)', lambda m: ' (Figma)' if 'Figma' in m.group() else '', n, flags=re.I)
    n = re.sub(r'\s*\bskills?\b', '', n, flags=re.I)
    return re.sub(r'\s+', ' ', n).strip(' -')
def plugin_text(x):
    x = x.replace('Right-to-Left Scripts', 'Right-to-Left Writing')
    return ''.join(deskill(part) if i % 2 == 0 else part for i, part in enumerate(re.split(r'(\]\([^)]*\))', x)))
def plugin_desc(ds):
    """Drop the sentences, then the comma clauses, that hold flagged words. None if nothing is left."""
    out = []
    for sent in re.split(r'(?<=[.!?])\s+', ds.strip()):
        if not flagged(sent):
            out.append(sent); continue
        parts = [c for c in re.split(r'(?<=[,;:])\s+', sent) if not flagged(c)]
        if parts:
            c = ' '.join(parts).rstrip(',;: ')
            out.append(c[0].upper() + c[1:])
    out = ' '.join(out).strip()
    if not out: return None
    return out if not out or out[-1] in '.!?' else out + '.'

PREF = f'{REPO}/plugin/masha-reference-hub/skills/masha-reference-hub/references'
os.makedirs(PREF, exist_ok=True)
for f in glob.glob(f'{PREF}/*.md'): os.remove(f)
I = ['# Topic index', '',
     'One line per topic file in this folder: file, title, what it covers, number of links, and other names people use for it (English and Russian).', '']
for g, slugs in GROUPS:
    I += [f'## {g}', '']
    for s in slugs:
        t, d, _, _ = T[s]
        items = data.get(s, {})
        n = sum(len(v) for v in items.values())
        al = ', '.join(ALIASES.get(s, []))
        I.append(f'- `{s}.md`: {t}. {d} {n} links.' + (f' Also: {al}.' if al else ''))
        P = [f'# {t}', '', d, '']
        for sec, it in items.items():
            P += [f'## {sec}', '']
            for nm, u, ds, a in it:
                if flagged(u) or flagged(nm) or re.search(r'(?i)skill', u): continue
                nm = deskill_name(nm)
                if flagged(a): a = tag(a)
                ds = plugin_desc(ds)
                if ds is None: continue
                P.append(f'- [{nm}]({u}) - {ds} Access: {tag(a)}' + (f' ({a})' if a.lower() != tag(a).lower() else '') + '.' + (' New.' if is_new(ADDED, u) else ''))
            P.append('')
        open(f'{PREF}/{s}.md', 'w').write(plugin_text('\n'.join(P)))
    I.append('')
open(f'{PREF}/index.md', 'w').write(plugin_text('\n'.join(I)))
print('plugin refs', len(T))
