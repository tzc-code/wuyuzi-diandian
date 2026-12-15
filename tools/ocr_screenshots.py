# -*- coding: utf-8 -*-
"""
ocr_screenshots.py —— 把文章里的「文字截图」转成 Markdown 正文

背景:
  该号常把以前写的文章/文档直接截图贴进来, 图片里的文字在纯文本归档里会丢。
  本脚本用本地 RapidOCR(onnxruntime, 无需联网/API)识别图中文字,
  去重后写回 store/<key>.json 的 inner HTML —— 因为 articles/*.md 由 store 生成,
  必须改源头才不会被下次 build_repo.py 覆盖。

用法:
  python tools/ocr_screenshots.py --title 巴顿减速带     # 指定标题
  python tools/ocr_screenshots.py --pending              # 处理尚未 OCR 的(供 sync.py 调用)
  python tools/ocr_screenshots.py --mark-all             # 一次性把现存条目标记为已处理(不做 OCR)
"""
import os, re, sys, json, html, hashlib, argparse, difflib
import numpy as np
from PIL import Image

TOOLS = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import fetch_articles as F

STORE = os.path.join(HERE, 'store')
IMG_DIR = os.path.join(HERE, 'images')
DONE_FILE = os.path.join(HERE, 'state', 'ocr_done.json')   # 已处理的 store key 清单(避免改 90 个旧文件)

try:
    from rapidocr_onnxruntime import RapidOCR
except ImportError:
    RapidOCR = None

# 截图里的状态栏/导航/评论区等 UI 噪声
NOISE = re.compile(
    r'^(\d{1,2}:\d{2}|5G|4G|86|17|JJ|顶|管理与分析|'
    r'评论|评论\d*|转发\s*\d+|评论设置|任何人都可以评论.*|'
    r'\d{4}-\d{2}-\d{2}\s*\d{1,2}:\d{2}\s*·\s*.+)$'
)
PUNCT = re.compile(r'[^\u4e00-\u9fffA-Za-z0-9]+')
IMG_TAG = re.compile(r'<img[^>]*\x00IMG(\d+)\x00[^>]*>', re.I)

def load_done():
    try:
        return set(json.load(open(DONE_FILE, encoding='utf-8')))
    except Exception:
        return set()


def save_done(done):
    json.dump(sorted(done), open(DONE_FILE, 'w', encoding='utf-8'), ensure_ascii=False)


_engine = None
def engine():
    global _engine
    if _engine is None:
        _engine = RapidOCR()
    return _engine


def norm(s):
    return PUNCT.sub('', s or '')


def similar(a, b):
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return False
    if na in nb or nb in na:
        return True
    return difflib.SequenceMatcher(None, na, nb).ratio() >= 0.86


def ocr_file(path, collage=False):
    """返回按段落合并的文本列表。collage=多栏拼图 -> 只取上半部分正文。"""
    im = Image.open(path)
    if collage:
        # 多栏截图小字会被 OCR 上下错行; 上半部分是正常的单栏正文, 下半部分
        # 往往在后续截图里有更清晰的版本, 因此只取上半部分。
        im = im.crop((0, 0, im.width, int(im.height * 0.48)))
    result, _ = engine()(np.array(im))
    lines = []
    for box, txt, score in (result or []):
        t = (txt or '').strip()
        if not t or NOISE.match(t) or float(score) < 0.55:
            continue
        if len(norm(t)) < 2:
            continue
        y = sum(p[1] for p in box) / len(box)
        lines.append((y, t))
    lines.sort(key=lambda x: x[0])   # 按 y 坐标排, 不能按文本排

    paras, cur, prev_y = [], [], None
    for y, t in lines:
        if prev_y is not None and y - prev_y > 100:
            paras.append(''.join(cur))
            cur = []
        cur.append(t)
        prev_y = y
    if cur:
        paras.append(''.join(cur))
    return [p for p in paras if len(norm(p)) >= 6], len(lines or [])


def local_path(url):
    ext = '.jpg'
    m = re.search(r'wx_fmt=([a-zA-Z0-9]+)', url)
    if m:
        ext = '.' + m.group(1).lower()
    else:
        p = url.split('?')[0]
        if '.' in p[-6:]:
            ext = os.path.splitext(p)[1].lower() or '.jpg'
    if ext in ('.jpeg', '.jfif'):
        ext = '.jpg'
    hn = hashlib.md5(url.encode()).hexdigest()[:16]
    return os.path.join(IMG_DIR, hn + ext)


def process(store_path, label='', done=None):
    s = json.load(open(store_path, encoding='utf-8'))
    key = os.path.splitext(os.path.basename(store_path))[0]
    done = load_done() if done is None else done
    if not s.get('ok') or not s.get('imgs') or key in done:
        return False
    inner = s.get('inner') or ''
    seen = []                       # 已收录段落, 跨图去重
    per_img = {}
    img_tags = list(IMG_TAG.finditer(inner))
    for m in img_tags:
        i = int(m.group(1))
        if i >= len(s['imgs']):
            continue
        path = local_path(s['imgs'][i])
        if not os.path.exists(path):
            continue
        paras, nlines = ocr_file(path, collage=False)
        if nlines > 30:             # 多栏拼图, 重取上半部分
            paras, nlines = ocr_file(path, collage=True)
        # 判定为「文字截图」: 足够多的文字行
        if nlines < 8 or sum(len(norm(p)) for p in paras) < 80:
            continue
        fresh = [p for p in paras if not any(similar(p, q) for q in seen)]
        seen.extend(fresh)
        if fresh:
            per_img[i] = fresh
    if not per_img:
        done.add(key)
        save_done(done)
        return False

    def inject(m):
        i = int(m.group(1))
        paras = per_img.get(i)
        if not paras:
            return m.group(0)
        body = '<br>'.join(html.escape(p) for p in paras)
        return m.group(0) + '<p>【图中文字】<br>%s</p>' % body

    s['inner'] = IMG_TAG.sub(inject, inner)
    s['ocr_imgs'] = sorted(per_img)
    json.dump(s, open(store_path, 'w', encoding='utf-8'), ensure_ascii=False)
    done.add(key)
    save_done(done)
    print('  OCR %-24s %d 图 / %d 段' % (label, len(per_img), len(seen)))
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--title', action='append', default=[])
    ap.add_argument('--pending', action='store_true')
    ap.add_argument('--mark-all', action='store_true')
    a = ap.parse_args()
    if RapidOCR is None:
        print('!! rapidocr_onnxruntime 未安装, 跳过 OCR')
        return
    files = sorted(f for f in os.listdir(STORE) if f.endswith('.json'))
    done = load_done()
    n = 0
    for fn in files:
        p = os.path.join(STORE, fn)
        try:
            s = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        key = os.path.splitext(fn)[0]
        if a.mark_all:
            done.add(key)
            continue
        hit = (s.get('title') in a.title) if a.title else (a.pending and key not in done)
        if hit and process(p, s.get('title') or fn, done):
            n += 1
    if a.mark_all:
        save_done(done)
    print('ocr updated =', n)


if __name__ == '__main__':
    main()
