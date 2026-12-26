#!/usr/bin/env python3
"""Build a single self-contained, GitBook-style PAGED mobile reader — offline-robust.

Works even where JavaScript is disabled (iOS Files/Quick Look): pages are a readable
scroll by default; JS (Safari, Documents app, etc.) upgrades to one-page-at-a-time.
- Math: pandoc --mathml (native WebKit, no JS)
- Mermaid: PRE-RENDERED to static SVG (no JS, no mermaid.js) — pass --svg-dir
- TOC drawer: CSS checkbox hack (opens without JS); prev/next are static anchors
- Images/CSS embedded (--embed-resources) -> one offline file
"""
import argparse, os, re, subprocess, sys, posixpath, tempfile

def esc(s):  return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def escattr(s): return s.replace("&","&amp;").replace('"',"&quot;").replace("<","&lt;")

def zoom_figure(content, key, width, css_class):
    control, region = f"zoom-{key}", f"visual-{key}"
    # img can occur inside a Pandoc paragraph; phrasing elements remain valid there.
    outer, viewport = ("span", "span") if css_class == "illustration" else ("figure", "div")
    return (
        f'<{outer} class="{css_class}" style="--diagram-width:{width}px">'
        f'<input class="diagram-zoom-toggle" type="checkbox" id="{control}" '
        f'aria-controls="{region}">'
        f'<label class="diagram-zoom-label" for="{control}">放大查看（可横向滚动）</label>'
        f'<{viewport} class="diagram-viewport" id="{region}">{content}</{viewport}></{outer}>'
    )

def diagram_figure(svg, index):
    # Only accept a finite positive numeric SVG viewport width as CSS.
    viewbox = re.search(r'\bviewBox=["\']([^"\']+)["\']', svg)
    width = 960
    if viewbox:
        values = viewbox.group(1).replace(",", " ").split()
        if len(values) == 4 and re.fullmatch(r'\d+(?:\.\d+)?', values[2]):
            candidate = float(values[2])
            if 0 < candidate <= 100000:
                width = max(960, candidate)
    return zoom_figure(svg, f"diagram-{index}", f"{width:g}", "diagram")

def zoom_images(html):
    index = 0
    def replace(match):
        nonlocal index
        result = zoom_figure(match.group(0), f"image-{index}", "960", "illustration")
        index += 1
        return result
    # Pandoc emits HTML img tags; do not touch SVG <image> elements. Images inside a link
    # (badges, linked thumbnails) keep their link behaviour and get no zoom control, which
    # would otherwise nest interactive elements inside <a>.
    parts = re.split(r'(<a\b[^>]*>.*?</a>)', html, flags=re.S | re.I)
    return "".join(part if i % 2 else re.sub(r'<img\b[^>]*>', replace, part)
                   for i, part in enumerate(parts))

def parse_summary(book_dir):
    items, seen = [], set()
    with open(os.path.join(book_dir, "SUMMARY.md"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r'^#{2,3}\s+(.+?)\s*$', line)
            if m: items.append(("part", m.group(1))); continue
            m = re.match(r'^(\s*)[-*]\s+\[(.*?)\]\(([^)]+?)\)', line)
            if m:
                indent, title, path = m.group(1), m.group(2).strip(), m.group(3).strip()
                if path.endswith(".md") and path not in seen and os.path.isfile(os.path.join(book_dir, path)):
                    seen.add(path)
                    items.append(("file", path, title, min(len(indent.replace("\t","  "))//2, 2)))
    return items

def fix_inline_dollar(text):
    def repl(m):
        s, e = m.start(), m.end(); inner = m.group(1)
        if "\n" in inner: return m.group(0)
        ls = text.rfind("\n", 0, s) + 1
        le = text.find("\n", e); le = len(text) if le < 0 else le
        if text[ls:s].strip() == "" and text[e:le].strip() == "": return m.group(0)
        return "$" + inner.strip() + "$"
    return re.sub(r'\$\$(.+?)\$\$', repl, text, flags=re.DOTALL)

def localize_gitbook_links(page_html, path_to_id, site):
    """Point same-book chapter links at the pages bundled in this reader."""
    prefix = "https://yeasy.gitbook.io/" + site + "/"
    routes = {}
    for path, page_id in path_to_id.items():
        if not path.endswith(".md"):
            continue
        route = path.removesuffix(".md").removesuffix("/README").lower()
        routes[route] = page_id

    for route, page_id in list(routes.items()):
        if route.startswith("examples/"):
            routes["16_appendix/" + route.removeprefix("examples/")] = page_id

    def local_href(match):
        route = match.group(1).rstrip("/").lower()
        page_id = routes.get(route)
        if page_id is None:
            # GitBook adds the SUMMARY part heading ahead of the source path.
            part, _, chapter = route.partition("/")
            if part.startswith("di-") or part == "fu-lu":
                page_id = routes.get(chapter)
        if page_id and match.group(2):
            return f'href="{match.group(2)}" data-page="{page_id}"'
        return f'href="#{page_id}"' if page_id else match.group(0)

    return re.sub(r'href="' + re.escape(prefix) + r'([^"?#]+)(#[^"]+)?"', local_href, page_html)


def process_file(text, reldir, mermaid_store, path_to_id):
    def grab(m):
        idx = len(mermaid_store); mermaid_store.append(m.group(1))
        return f"\n\nMERMAIDZZ{idx}ZZ\n\n"
    text = re.sub(r'```mermaid[ \t]*\n(.*?)\n[ \t]*```', grab, text, flags=re.DOTALL)
    text = fix_inline_dollar(text)
    text = re.sub(r'\[!\[[^\]]*\]\(https?://[^)]*\)\]\([^)]*\)', '', text)
    text = re.sub(r'!\[[^\]]*\]\(https?://[^)]*\)', '', text)
    text = re.sub(r'^\s*\[\]\([^)]*\)\s*$', '', text, flags=re.M)
    def md_img(m):
        alt, url = m.group(1), m.group(2).strip()
        if url.startswith(("http://","https://","/","data:")): return m.group(0)
        return f"![{alt}]({posixpath.normpath(posixpath.join(reldir, url))})"
    text = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', md_img, text)
    def html_img(m):
        src = m.group(1)
        if src.startswith(("http://","https://","/","data:")): return m.group(0)
        return m.group(0).replace(f'src="{src}"', f'src="{posixpath.normpath(posixpath.join(reldir, src))}"')
    text = re.sub(r'<img\s+[^>]*src="([^"]+)"[^>]*>', html_img, text)
    def md_link(m):
        label, target = m.group(1), m.group(2).strip()
        target, _, fragment = target.partition("#")
        if not target.endswith(".md"): return m.group(0)
        path = posixpath.normpath(posixpath.join(reldir, target))
        pid = path_to_id.get(f"{path}#{fragment}") or path_to_id.get(path)
        if pid and fragment and path in path_to_id:
            return f'[{label}](#{fragment}){{data-page="{pid}"}}'
        return f"[{label}](#{pid})" if pid else m.group(0)
    text = re.sub(r'(?<!\!)\[([^\]]*)\]\(([^)]+?\.md(?:#[^)]*)?)\)', md_link, text)
    return text

TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="$title$">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0d1117" media="(prefers-color-scheme: dark)">
<title>$title$</title>
<style>
:root{--bg:#fdfdfb;--fg:#1f2328;--muted:#656d76;--link:#0969da;--border:#d8dee4;--code-bg:#eef0ee;--pre-bg:#f6f8fa;--accent:#8250df;--bar:#ffffffe6;--sb:#f7f7f5}
@media (prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--muted:#9198a1;--link:#4493f8;--border:#30363d;--code-bg:#1c2128;--pre-bg:#161b22;--accent:#bc8cff;--bar:#0d1117e6;--sb:#10141a}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font-family:-apple-system,BlinkMacSystemFont,"SF Pro SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif;font-size:17px;line-height:1.8;letter-spacing:.01em;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
a{color:var(--link);text-decoration:none}a:active{opacity:.6}
.nav-toggle{position:absolute;opacity:0;pointer-events:none}
.topbar{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:.6rem;padding:.5rem .8rem;padding-top:max(.5rem,env(safe-area-inset-top));background:var(--bar);backdrop-filter:saturate(180%) blur(12px);-webkit-backdrop-filter:saturate(180%) blur(12px);border-bottom:1px solid var(--border)}
#tocBtn{font-size:1.3rem;color:var(--fg);padding:.1rem .4rem;cursor:pointer;line-height:1;user-select:none}
#crumb{font-size:.95rem;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1}
#prog{font-size:.8rem;color:var(--muted);white-space:nowrap}
#content{max-width:44rem;margin:0 auto;padding:1rem 1.1rem 2rem}
/* default = readable scroll (works with NO JavaScript). JS upgrades to paged. */
.page{scroll-margin-top:4rem}
body.js .page{display:none}
body.js .page.active{display:block;animation:fade .2s ease}
body.js .page:not(.active) .pn-wrap{display:none}
@keyframes fade{from{opacity:.4}to{opacity:1}}
h1,h2,h3,h4{line-height:1.35;font-weight:700;scroll-margin-top:4rem}
h1{font-size:1.6rem;margin:1rem 0 1rem;padding-bottom:.4rem;border-bottom:2px solid var(--border)}
h2{font-size:1.32rem;margin:1.8rem 0 .9rem}h3{font-size:1.12rem;margin:1.5rem 0 .7rem}h4{font-size:1rem;color:var(--muted);margin:1.2rem 0 .6rem}
p{margin:.9rem 0}
code{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;font-size:.88em}
:not(pre)>code{background:var(--code-bg);padding:.15em .4em;border-radius:6px;word-break:break-word}
pre{background:var(--pre-bg);border:1px solid var(--border);border-radius:10px;padding:.9rem 1rem;overflow-x:auto;line-height:1.5;font-size:.84rem;-webkit-overflow-scrolling:touch}
pre code{background:none;padding:0;font-size:inherit}
.sequence-panel{margin:1.3rem 0}
.diagram,.illustration{display:block;text-align:center;margin:1.3rem 0}
.diagram-viewport{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}
.diagram svg{max-width:100%;height:auto}
.diagram-zoom-toggle{width:1.1rem;height:1.1rem;vertical-align:middle;accent-color:var(--accent)}
.diagram-zoom-label{display:inline-flex;align-items:center;min-height:44px;padding:0 .5rem;font-size:.85rem;color:var(--link);cursor:pointer}
.diagram-zoom-toggle:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.diagram-zoom-toggle:checked~.diagram-viewport svg,.diagram-zoom-toggle:checked~.diagram-viewport img{width:var(--diagram-width)!important;max-width:none!important;height:auto}
.diagram-fallback{display:block;text-align:left;white-space:pre;overflow-x:auto;background:var(--pre-bg);border:1px dashed var(--border);border-radius:10px;padding:.9rem 1rem;font-size:.8rem;color:var(--muted)}
math{font-size:1.02em}
math[display="block"]{display:block;overflow-x:auto;overflow-y:hidden;max-width:100%;padding:.4rem 0;-webkit-overflow-scrolling:touch}
#content table{display:block;width:max-content;max-width:100%;overflow-x:auto;border-collapse:collapse;font-size:.9rem;margin:1rem 0;-webkit-overflow-scrolling:touch}
th,td{border:1px solid var(--border);padding:.5rem .7rem;text-align:left}th{background:var(--pre-bg);font-weight:600}
img{max-width:100%;height:auto;display:block;margin:1rem auto;border-radius:8px}
blockquote{margin:1rem 0;padding:.3rem 1rem;border-left:4px solid var(--accent);color:var(--muted);background:var(--pre-bg);border-radius:0 8px 8px 0}
hr{border:none;border-top:1px solid var(--border);margin:2rem 0}
ul,ol{padding-left:1.4rem}li{margin:.3rem 0}
.pn-wrap{display:flex;gap:.6rem;margin:2.5rem 0 1rem;border-top:1px solid var(--border);padding-top:1.2rem}
.pn{flex:1;display:flex;flex-direction:column;gap:.2rem;padding:.7rem .9rem;border:1px solid var(--border);border-radius:12px;background:var(--pre-bg);min-width:0}
.pn-next{text-align:right}.pn-empty{visibility:hidden;border:none;background:none}
.pn-dir{font-size:.75rem;color:var(--muted)}
.pn-t{font-size:.9rem;font-weight:600;color:var(--fg);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#sidebar{position:fixed;top:0;left:0;z-index:50;width:84%;max-width:340px;height:100%;background:var(--sb);border-right:1px solid var(--border);overflow-y:auto;transform:translateX(-102%);transition:transform .26s ease;padding-bottom:3rem;-webkit-overflow-scrolling:touch;box-shadow:2px 0 24px #00000022}
.nav-toggle:checked ~ #sidebar{transform:none}
.toc-head{font-weight:700;font-size:1.1rem;padding:max(1rem,env(safe-area-inset-top)) 1.2rem 1rem;border-bottom:1px solid var(--border);position:sticky;top:0;background:var(--sb)}
#sidebar ul{list-style:none;padding:0;margin:.4rem 0}
.toc-part{font-size:.78rem;font-weight:700;color:var(--muted);padding:1rem 1.2rem .3rem;margin-top:.3rem}
.toc-link a{display:block;padding:.4rem 1.2rem;color:var(--fg);font-size:.92rem;line-height:1.4;border-left:3px solid transparent}
.toc-link.lvl1 a{padding-left:2rem;color:var(--muted);font-size:.88rem}
.toc-link.lvl2 a{padding-left:2.8rem;color:var(--muted);font-size:.85rem}
.toc-link a.active{color:var(--accent);border-left-color:var(--accent);background:var(--pre-bg);font-weight:700}
#backdrop{position:fixed;inset:0;z-index:40;background:#00000055;opacity:0;visibility:hidden;transition:opacity .26s}
.nav-toggle:checked ~ #backdrop{opacity:1;visibility:visible}
@media (min-width:1024px){
 #sidebar{transform:none;box-shadow:none}#tocBtn{display:none}#backdrop{display:none}
 .topbar{padding-left:calc(340px + .8rem)}#content{margin-left:340px}
}
</style>
</head>
<body>
<input type="checkbox" id="navToggle" class="nav-toggle">
<header class="topbar"><label for="navToggle" id="tocBtn" aria-label="目录">&#9776;</label><span id="crumb">$title$</span><span id="prog"></span></header>
<label for="navToggle" id="backdrop"></label>
<aside id="sidebar"><!--SIDEBAR--></aside>
<main id="content">
$body$
</main>
<script>
(function(){
 document.body.classList.add('js');
 var pages=[].slice.call(document.querySelectorAll('.page'));
 if(!pages.length)return;
 var order=pages.map(function(p){return p.id});
 var titleById={}; pages.forEach(function(p){titleById[p.id]=p.getAttribute('data-title')||p.id});
 var sb=document.getElementById('sidebar'),crumb=document.getElementById('crumb'),prog=document.getElementById('prog'),toggle=document.getElementById('navToggle');
 function curId(){var a=document.querySelector('.page.active');return a?a.id:order[0]}
 function setToc(id){var ls=sb.querySelectorAll('a[data-target]');for(var i=0;i<ls.length;i++){var on=ls[i].getAttribute('data-target')===id;ls[i].classList.toggle('active',on);if(on)ls[i].scrollIntoView({block:'nearest'})}}
 function decodeHash(raw){try{return decodeURIComponent(raw)}catch(_){return raw}}
 function findAnchor(page,id){
   if(!id)return null;
   var target=document.getElementById(id);
   if(target&&page.contains(target))return target;
   // Pandoc appends a number to repeated headings in the combined document.
   var prefix=id+'-',all=page.querySelectorAll('[id]');
   for(var i=0;i<all.length;i++){
     if(all[i].id===id||all[i].id.indexOf(prefix)===0&&/^\d+$$/.test(all[i].id.slice(prefix.length)))return all[i]
   }
   return null
 }
 function show(id,anchor){
   var i=order.indexOf(id);if(i<0){i=0;id=order[0]}
   for(var k=0;k<pages.length;k++)pages[k].classList.toggle('active',k===i);
   crumb.textContent=titleById[id];prog.textContent=(i+1)+' / '+order.length;
   setToc(id);if(toggle)toggle.checked=false;
   var de=document.documentElement,sbv=de.style.scrollBehavior;
   de.style.scrollBehavior='auto';
   var target=findAnchor(pages[i],anchor);
   if(target)target.scrollIntoView({block:'start'});else window.scrollTo(0,0);
   de.style.scrollBehavior=sbv;
   var next=target?target.id:id;
   if(decodeHash(location.hash.slice(1))!==next)history.replaceState(null,'','#'+next)
 }
 function navigate(raw,pageId){
   var id=decodeHash(raw);
   if(order.indexOf(pageId)>=0){show(pageId,id);return true}
   if(order.indexOf(id)>=0){show(id);return true}
   var target=document.getElementById(id),page=target&&target.closest('.page');
   if(page){show(page.id,id);return true}
   return false
 }
 document.addEventListener('click',function(e){
   var a=e.target.closest('a[href^="#"]');
   if(a&&navigate(a.getAttribute('href').slice(1),a.getAttribute('data-page')))e.preventDefault()
 });
 window.addEventListener('keydown',function(e){if(e.target.tagName==='INPUT')return;if(e.key==='ArrowRight'){var i=order.indexOf(curId());if(i<order.length-1)show(order[i+1])}else if(e.key==='ArrowLeft'){var j=order.indexOf(curId());if(j>0)show(order[j-1])}});
 window.addEventListener('hashchange',function(){navigate(location.hash.slice(1))});
 // Embedded images can move a heading after the initial layout.
 var initial=location.hash.slice(1);
 if(initial&&order.indexOf(initial)<0){
   history.scrollRestoration='manual';
   window.addEventListener('load',function(){if(location.hash.slice(1)===initial)navigate(initial)});
 }
 if(!navigate(initial))show(order[0]);
})();
</script>
</body>
</html>
'''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book-dir", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--svg-dir", required=True, help="dir with pre-rendered d-1.svg .. d-N.svg")
    a = ap.parse_args()
    book_dir = os.path.abspath(a.book_dir)

    items = parse_summary(book_dir)
    page_meta, path_to_id, pidc = [], {}, 0
    for it in items:
        if it[0] == "file":
            _, path, title, lvl = it
            page_meta.append((f"p{pidc}", path, title, lvl))
            path_to_id[posixpath.normpath(path)] = f"p{pidc}"; pidc += 1
    # SUMMARY is navigation metadata, not a reader page. A part link opens its
    # first body page, so the existing paged navigation also works offline.
    pending_parts = []
    for it in items:
        if it[0] == "part":
            slug = re.sub(r"[^\w\- ]", "", it[1].lower()).replace(" ", "-")
            pending_parts.append(f"SUMMARY.md#{slug}")
        elif pending_parts:
            for key in pending_parts:
                path_to_id[key] = path_to_id[posixpath.normpath(it[1])]
            pending_parts.clear()
    id_to_title = {pi: ti for (pi, _, ti, _) in page_meta}

    mermaid_store, chunks, pi = [], [], 0
    for it in items:
        if it[0] != "file": continue
        _, path, title, lvl = it
        with open(os.path.join(book_dir, path), encoding="utf-8") as f: txt = f.read()
        txt = process_file(txt, posixpath.dirname(path), mermaid_store, path_to_id)
        chunks.append(f'\n\nPGBKZZp{pi}ZZ\n\n{txt}\n\n'); pi += 1
    combined = "\n".join(chunks)
    print(f"  pages: {len(page_meta)}, mermaid blocks: {len(mermaid_store)}")

    # Load every pre-rendered SVG. Publication builds must never silently
    # substitute Mermaid source for a diagram that failed to render.
    svgs, missing = [], []
    for i in range(len(mermaid_store)):
        p = os.path.join(a.svg_dir, f"d-{i+1}.svg")
        if os.path.isfile(p) and os.path.getsize(p) > 0:
            s = open(p, encoding="utf-8").read()
            j = s.find("<svg"); s = s[j:] if j > 0 else s
            s = s.replace("my-svg", f"mmd{i}")
            svgs.append(s)
        else:
            missing.append(p)
    if missing:
        print(
            f"HTML BUILD FAILED: {len(missing)}/{len(mermaid_store)} Mermaid SVGs are missing",
            file=sys.stderr,
        )
        for path in missing[:10]:
            print(f"  missing: {path}", file=sys.stderr)
        sys.exit(1)

    # sidebar TOC
    sb = ['<div class="toc-head">目录</div><ul>']; fi = 0
    for it in items:
        if it[0] == "part": sb.append(f'<li class="toc-part">{esc(it[1])}</li>')
        else:
            pidi, _, title, lvl = page_meta[fi]; fi += 1
            sb.append(f'<li class="toc-link lvl{lvl}"><a data-target="{pidi}" href="#{pidi}">{esc(title)}</a></li>')
    sb.append('</ul>'); sidebar_html = "".join(sb)

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".md", dir=book_dir, encoding="utf-8", delete=False
    ) as source:
        source.write(combined)
        tmp_md = source.name
    try:
        with tempfile.TemporaryDirectory(prefix="book-html-") as temp_dir:
            tpl = os.path.join(temp_dir, "template.html")
            out_tmp = os.path.join(temp_dir, "reader.html")
            with open(tpl, "w", encoding="utf-8") as f: f.write(TEMPLATE)
            cmd = ["pandoc", tmp_md, "-f", "markdown+lists_without_preceding_blankline+gfm_auto_identifiers", "-t", "html5",
                   "--standalone", "--embed-resources", "--mathml",
                   "--template", tpl, "--metadata", f"title={a.title}", "-o", out_tmp]
            print("  running pandoc ...")
            r = subprocess.run(cmd, cwd=book_dir, capture_output=True, text=True)
            if r.returncode != 0:
                print("PANDOC FAILED:\n", r.stderr[:4000]); sys.exit(1)
            with open(out_tmp, encoding="utf-8") as f: html = f.read()
    finally:
        if os.path.exists(tmp_md): os.remove(tmp_md)
    # swap mermaid placeholders -> pre-rendered inline SVG (2nd pass catches any not in <p>)
    html = zoom_images(html)
    def mrepl(m): return diagram_figure(svgs[int(m.group(1))], int(m.group(1)))
    html = re.sub(r'<p>\s*MERMAIDZZ(\d+)ZZ\s*</p>', mrepl, html)
    html = re.sub(r'MERMAIDZZ(\d+)ZZ', mrepl, html)
    # split <main> into pages, append static prev/next nav per page
    mm = re.search(r'(<main id="content">)(.*?)(</main>)', html, flags=re.DOTALL)
    segs = re.split(r'<p>\s*PGBKZZ(p\d+)ZZ\s*</p>', mm.group(2))
    def navhtml(i):
        out = ['<nav class="pn-wrap">']
        if i > 0:
            pid, _, pt, _ = page_meta[i-1]
            out.append(f'<a class="pn pn-prev" href="#{pid}"><span class="pn-dir">&#8592; 上一页</span><span class="pn-t">{esc(pt)}</span></a>')
        else: out.append('<span class="pn pn-empty"></span>')
        if i < len(page_meta)-1:
            nid, _, nt, _ = page_meta[i+1]
            out.append(f'<a class="pn pn-next" href="#{nid}"><span class="pn-dir">下一页 &#8594;</span><span class="pn-t">{esc(nt)}</span></a>')
        out.append('</nav>'); return "".join(out)
    pages_html = []
    for k in range(1, len(segs), 2):
        pid, seg = segs[k], segs[k+1]
        idx = order_idx = [pm[0] for pm in page_meta].index(pid)
        if page_meta[idx][1] == "README.md":
            seg = localize_gitbook_links(seg, path_to_id, 'ai_security_guide')
        pages_html.append(f'<section class="page" id="{pid}" data-title="{escattr(id_to_title[pid])}">{seg}{navhtml(idx)}</section>')
    new_main = mm.group(1) + '<div id="pages">' + "".join(pages_html) + '</div>' + mm.group(3)
    html = html[:mm.start()] + new_main + html[mm.end():]
    html = html.replace("<!--SIDEBAR-->", sidebar_html)

    leftover = len(re.findall(r'MERMAIDZZ\d+ZZ|PGBKZZ', html))
    n_svg = html.count('class="diagram"')
    if leftover or n_svg != len(mermaid_store) or len(pages_html) != len(page_meta):
        print(
            "HTML BUILD FAILED: "
            f"pages {len(pages_html)}/{len(page_meta)}, "
            f"Mermaid {n_svg}/{len(mermaid_store)}, placeholders {leftover}",
            file=sys.stderr,
        )
        sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f: f.write(html)
    size = os.path.getsize(a.out) / 1048576
    n_math = html.count('<math'); n_img = html.count('data:image')
    print(f"  pages: {len(pages_html)} | inline svg: {n_svg} | <math>: {n_math} | images: {n_img} | leftover: {leftover}")
    print(f"  OUTPUT: {a.out}  ({size:.2f} MB)")

if __name__ == "__main__":
    main()
