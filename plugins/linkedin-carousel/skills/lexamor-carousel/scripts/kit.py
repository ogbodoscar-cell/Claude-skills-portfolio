# -*- coding: utf-8 -*-
"""Lexamor carousel kit. Run your build script from an empty work folder where setup.sh has run.

    import kit
    c = kit.Carousel("Title", CAST, key="short-slug")
    c.page('navy', c.head('Line one', 'line two', 100), c.text('One flowing sentence.'), c.fig('name', 20, 440), 700)
    c.build('File name')      # -> File name.html, File name.pdf, preview-1.png ...
"""
import base64, html, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY, GOLD, WHITE = '#17275C', '#C5A35C', '#FFFFFF'
VIEWBOX = {"x": "-25", "y": "-70", "width": "900", "height": "1270"}

def _read(*p, mode='r'):
    with open(os.path.join(*p), mode, **({} if 'b' in mode else {'encoding': 'utf-8'})) as f:
        return f.read()

def _face(family, pkg, weight):
    out = ''
    for sub, rng in (('latin', 'U+0000-00FF,U+2000-206F,U+2190-2193,U+2212'), ('latin-ext', 'U+0100-024F,U+20A0-20C0')):
        data = base64.b64encode(_read(f'node_modules/@fontsource/{pkg}/files/{pkg}-{sub}-{weight}-normal.woff2', mode='rb')).decode()
        out += f"@font-face{{font-family:'{family}';font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2');unicode-range:{rng}}}"
    return out

class Carousel:
    def __init__(self, title, cast, key='carousel', extra_css=''):
        """cast: {name: {body, face, hair, accessory?, facialHair?}} using react-peeps names."""
        self.title, self.key, self.extra_css = title, key, extra_css
        self.pages, self._n = [], 0
        with open('cast.json', 'w') as f:
            json.dump({k: dict(v, viewBox=v.get('viewBox', VIEWBOX)) for k, v in cast.items()}, f)
        env = dict(os.environ, NODE_PATH=os.path.abspath('node_modules'))
        subprocess.run(['node', os.path.join(HERE, 'peeps.js'), 'cast.json', 'figs.json'], check=True, env=env)
        self.figs = json.loads(_read('figs.json'))
        self.logo = 'data:image/png;base64,' + base64.b64encode(_read(HERE, '..', 'assets', 'emblem.png', mode='rb')).decode()

    # --- pieces
    def e(self, text, cls='', tag='p', style=''):
        """Any visible text: it is escaped and made editable."""
        self._n += 1
        s = f' style="{style}"' if style else ''
        return f'<{tag} class="ed {cls}" data-k="s{self._n}"{s}>{html.escape(text, quote=False)}</{tag}>'

    def head(self, first, second, size=94):
        return self.e(first, 'h', 'h2', f'font-size:{size}px') + self.e(second, 'h gold', 'h2', f'font-size:{size}px')

    def text(self, t):
        return self.e(t, 'say')

    def fig(self, name, left, width, bottom=0, extra=''):
        return (f'<div class="fig" style="left:{left}px;width:{width}px;height:{round(width*1200/850)}px;'
                f'bottom:{bottom}px;{extra}">{self.figs[name]}</div>')

    def page(self, theme, head, text, scene, limit):
        """theme 'navy' or 'white'. limit = lowest y (px) the heading block may reach before it hits the picture."""
        assert theme in ('navy', 'white'), 'backgrounds are navy or white only'
        self.pages.append((theme, head, text, scene, limit))

    # --- output
    def _html(self):
        total, out = len(self.pages), []
        for i, (theme, head, text, scene, limit) in enumerate(self.pages, 1):
            out.append(f'<div class="wrap"><div class="lab-n">Slide {i} of {total}<span class="warn">Text too long for this slide</span></div><div class="frame">'
                f'<section class="slide {theme}" data-limit="{limit}"><div class="brand"><span class="mark"><img src="{self.logo}" alt="Lexamor Partners emblem"></span>'
                f'<b>LEXAMOR PARTNERS</b><span class="num">{i} / {total}</span></div>'
                f'<div class="scene">{scene}</div><div class="main">{head}{text}</div></section></div></div>')
        css = (_face('LXSerif', 'source-serif-4', 700) + ''.join(_face('LXSans', 'inter', w) for w in (400, 600, 700))
               + _read(HERE, 'base.css') + self.extra_css)
        script = _read(HERE, 'editor.js').replace('__KEY__', self.key)
        return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>Carousel: {html.escape(self.title)}</title><style>{css}</style></head><body>'
                '<div class="bar"><p>Tap any text to edit it. Use A− / A+ to resize the selected text. Press Save when done.</p>'
                '<button class="go" id="save">Save</button><button id="minus">A−</button><button id="plus">A+</button><button id="reset">Reset</button><span id="status"></span></div>'
                + ''.join(out) + f'<script>{script}</script></body></html>')

    def build(self, name):
        assert 1 < len(self.pages) <= 10, 'a carousel has at most 10 slides'
        from playwright.sync_api import sync_playwright
        from pypdf import PdfReader, PdfWriter
        path = os.path.abspath(name + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(self._html())
        raw, pdf = os.path.abspath('_raw.pdf'), os.path.abspath(name + '.pdf')
        with sync_playwright() as p:
            b = p.chromium.launch()
            g = b.new_page(viewport={'width': 1080, 'height': 1350})
            errors = []
            g.on('pageerror', lambda e: errors.append(str(e)))
            g.goto('file://' + path)
            g.wait_for_timeout(900)
            g.evaluate("""()=>{document.querySelectorAll('.bar,.lab-n').forEach(e=>e.remove());
              document.querySelectorAll('[contenteditable]').forEach(e=>e.removeAttribute('contenteditable'));
              const s=[...document.querySelectorAll('.slide')];document.body.innerHTML='';
              s.forEach(x=>{x.style.transform='none';x.style.position='relative';document.body.appendChild(x)})}""")
            g.add_style_tag(content='@page{size:1080px 1350px;margin:0}html,body{margin:0;padding:0;background:#fff;width:1080px}'
                                    '.slide{break-after:page;transform:none!important}.slide:last-child{break-after:auto}'
                                    '*{-webkit-print-color-adjust:exact;print-color-adjust:exact}')
            g.emulate_media(media='screen')
            g.wait_for_timeout(500)
            over = g.eval_on_selector_all('.slide', 'a=>a.map((s,i)=>{const m=s.querySelector(".main");return [i+1,m.offsetTop+m.offsetHeight,+s.dataset.limit]}).filter(r=>r[1]>r[2])')
            for i, el in enumerate(g.query_selector_all('.slide'), 1):
                el.screenshot(path=f'preview-{i}.png')
            g.pdf(path=raw, width='1080px', height='1350px', print_background=True, prefer_css_page_size=True)
            b.close()
        w = PdfWriter()
        for page in PdfReader(raw).pages:
            top = float(page.mediabox.top)
            for box in (page.mediabox, page.cropbox):
                box.lower_left, box.upper_right = (0, top - 1012.5), (810, top)
            w.add_page(page)
        w.add_metadata({'/Title': self.title, '/Author': 'Lexamor Partners'})
        with open(pdf, 'wb') as f:
            w.write(f)
        os.remove(raw)
        pages = len(PdfReader(pdf).pages)
        print(f'PDF: {pdf} | pages {pages} of {len(self.pages)} | {os.path.getsize(pdf)//1024} KB')
        print('TEXT TOO LONG (slide, bottom, limit):', over or 'none', '| page errors:', errors or 'none')
        assert pages == len(self.pages), 'page count differs from slide count'
        return pdf
