#!/usr/bin/env python3
"""把标题、数字、代码的字体装进网页。用法：python embed_fonts.py 页面.html
只装页面用到的字，所以文件很小；改了文字以后再运行一次。需要 fonttools，没有装就用系统字体。"""
import base64, html, io, pathlib, re, sys

DIR = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'fonts'
TITLE = re.compile(r'<(h[12])\b.*?</\1>|<p class="(?:lead|say)\b.*?</p>', re.S)  # 用宋体的地方
FONTS = [('Page Title', 700, 'NotoSerifSC-Bold'), ('Page Sans', 400, 'Inter-Regular'), ('Page Sans', 700, 'Inter-Bold'),
         ('Page Mono', 400, 'JetBrainsMono-Regular'), ('Page Mono', 700, 'JetBrainsMono-Bold')]

def embed(src):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    src = re.sub(r'<style id="fonts">.*?</style>\n?', '', src, flags=re.S)
    title = set(html.unescape(re.sub(r'<[^>]+>', '', ''.join(m[0] for m in TITLE.finditer(src)))))
    css, missing = [], []
    for family, weight, name in FONTS:
        font = TTFont(DIR / f'{name}.woff', recalcTimestamp=False); have = {chr(c) for c in font.getBestCmap()}
        if family == 'Page Title':
            missing = sorted(c for c in title - have if not c.isspace())
            opt = subset.Options(); opt.layout_features = ['kern']; opt.notdef_outline = True
            s = subset.Subsetter(opt); s.populate(text=''.join(title & have)); s.subset(font)
        font.flavor = 'woff'; buf = io.BytesIO(); font.save(buf)
        css.append(f'@font-face{{font-family:"{family}";font-weight:{weight};src:url(data:font/woff;base64,{base64.b64encode(buf.getvalue()).decode()}) format("woff")}}')
    block = '<style id="fonts">\n' + '\n'.join(css) + '\n</style>\n'
    return src.replace('<style>', block + '<style>', 1), missing

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    page = pathlib.Path(sys.argv[1])
    try: out, missing = embed(page.read_text(encoding='utf-8'))
    except ImportError: print('没有安装 fonttools，页面用系统字体，内容不受影响'); sys.exit(0)
    page.write_text(out, encoding='utf-8')
    print(f'✓ 字体已装进 {page.name}，现在 {page.stat().st_size // 1024} KB' + (f'；标题里这些字不在字库里，会用系统字体：{"".join(missing)}' if missing else ''))
