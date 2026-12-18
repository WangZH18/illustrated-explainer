#!/usr/bin/env python3
"""检查图解网页。用法：python check_page.py 页面.html [--names 甲,乙,6号]
查：剩余占位符；说明提到而同一图里没有的名字；图缺少说明或替代文字；
装有 playwright 时再查脚本报错和手机宽度溢出。有问题时退出码为 1。"""
import argparse, html, pathlib, re, sys

NAME = re.compile(r'\d+\s*号|[甲乙丙丁戊](?![\u4e00-\u9fff]*级)|(?<![A-Za-z])[A-Z]\d{1,2}(?![A-Za-z\d])')
text = lambda s: html.unescape(re.sub(r'<[^>]+>', ' ', s))

def check(src, extra=()):
    out = [f'占位符没填：{m}' for m in dict.fromkeys(re.findall(r'\{\{.*?\}\}', src, re.S))]
    for i, f in enumerate(re.findall(r'<figure\b.*?</figure>', src, re.S), 1):
        svgs, cap = re.findall(r'<svg\b.*?</svg>', f, re.S), re.search(r'<figcaption\b.*?</figcaption>', f, re.S)
        if not svgs: continue
        if not cap: out.append(f'第 {i} 个图没有说明')
        if any('aria-label=' not in s.split('>', 1)[0] for s in svgs): out.append(f'第 {i} 个图缺少 aria-label')
        drawn = re.sub(r'\s+', '', text(' '.join(svgs)))
        if not cap or not drawn: continue  # 由脚本绘制的图无法静态比对，请截图人工看
        c = text(cap[0]); names = {re.sub(r'\s+', '', n) for n in NAME.findall(c)} | {n for n in extra if n and n in c}
        out += [f'第 {i} 个图：说明提到“{n}”，图里没有' for n in sorted(names) if n not in drawn]
    return out

def browser(path):
    try: from playwright.sync_api import sync_playwright
    except ImportError: return [], '没有安装 playwright，跳过报错和手机宽度检查'
    out = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(); g = b.new_page(viewport={'width': 375, 'height': 800})
            g.on('pageerror', lambda e: out.append(f'脚本报错：{e}'))
            g.route(re.compile(r'^https?://'), lambda r: r.abort())
            g.goto(path.resolve().as_uri()); w = g.evaluate('document.documentElement.scrollWidth')
            if w > 376: out.append(f'手机宽度 375 时页面宽 {w}，会左右晃')
            b.close()
    except Exception as e: return out, f'浏览器检查没有完成：{str(e).splitlines()[0]}'
    return out, ''

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('page', type=pathlib.Path); a.add_argument('--names', default='')
    a = a.parse_args(); r = check(a.page.read_text(encoding='utf-8'), a.names.split(','))
    more, note = browser(a.page); r += more
    print('\n'.join('✗ ' + x for x in r) or '✓ 没有发现问题'); note and print('注意：' + note)
    sys.exit(bool(r))
