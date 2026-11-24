#!/usr/bin/env python3
"""Builds the combined presentation: start page + five views in one self-contained HTML file.
people_src.html / europcar_src.html get base.css and engine.js inlined at their markers."""
import json, pathlib, sys
here = pathlib.Path(__file__).parent
in_repo = here.name == 'src'
out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (here.parent / 'index.html' if in_repo else here / 'Tesla_Praesentation.html')
shell = (here / 'shell_template.html').read_text(encoding='utf-8')
css = (here / 'base.css').read_text(encoding='utf-8')
eng = (here / 'engine.js').read_text(encoding='utf-8')
mob_view = (here / 'mobile_view.css').read_text(encoding='utf-8')
mob_route = (here / 'mobile_route.html').read_text(encoding='utf-8')
mob_js = (here / 'mobile_view.js').read_text(encoding='utf-8')
mob_shell = (here / 'mobile_shell.css').read_text(encoding='utf-8')
def page(name):
    s = (here / name).read_text(encoding='utf-8')
    if '/*BASE_CSS*/' in s:
        s = s.replace('/*BASE_CSS*/', css).replace('<script>/*ENGINE_JS*/</script>', '<script>\n' + eng + '</script>')
    # mobile layer (below 640px only)
    s = s.replace('</head>', '<style>\n' + mob_view + '</style>\n</head>', 1)
    extra = mob_js + ('\n' + mob_route if name == 'folie3_werdegang.html' else '')
    s = s.replace('</body>', extra + '\n</body>', 1)
    return s
pages = ['folie3_werdegang.html', 'markt_src.html', 'store_src.html', 'people_src.html', 'tesla_src.html']
def js(s):
    return json.dumps(s, ensure_ascii=False).replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
marker = 'var SRC=[null,/*P1*/,/*P2*/,/*P3*/,/*P4*/,/*P5*/];'
assert marker in shell
shell = shell.replace('</head>', '<style>\n' + mob_shell + '</style>\n</head>', 1)
out = shell.replace(marker, 'var SRC=[null,' + ','.join(js(page(p)) for p in pages) + '];')
out_path.write_text(out, encoding='utf-8')
# standalone copies of the two new views (for Drive / direct opening)
for p, n in []:
    (out_path.parent / n).write_text(page(p), encoding='utf-8') if len(sys.argv) <= 1 and not in_repo else None
print('ok', out_path, len(out))
