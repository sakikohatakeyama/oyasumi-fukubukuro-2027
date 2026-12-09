# A案（osama.html / mogu.html）に商品説明・仕様と「全部届く」ブロックを入れる。何度実行しても同じ結果になる。
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG2KEY = {v['img']: k for k, v in {**KING_ITEMS, **MOGU_ITEMS}.items()}
ITEMS = {**KING_ITEMS, **MOGU_ITEMS}

def allA(st):
    n = len(st['items'])
    lis = ''.join(f'<li><img src="images/{ITEMS[k]["img"]}.jpg" alt=""><span>{ITEMS[k]["short"]}</span></li>' for k in st['items'])
    return (f'<!--allA--><div class="allA"><p class="allA__ttl">この<b>{n}点</b>が全部届いて</p>'
            f'<ul class="allA__grid allA__grid--{n}">{lis}</ul>'
            f'<p class="allA__eq">中身の通常価格の合計 <s>{st["total"]}円</s> → <b>{st["price"]}<small>円</small></b> <i>{st["off"]}%OFF</i></p></div><!--/allA-->')

def item_more(m):
    block, img = m.group(1), m.group(2)
    k = IMG2KEY.get(img)
    if not k: return block
    it = ITEMS[k]
    spec = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in it['spec'])
    spec = f'<dl class="item__dl">{spec}</dl>' if spec else ''
    return block + f'\n    <!--more--><div class="item__more"><p class="item__desc">{it["desc"]}</p>{spec}</div><!--/more-->'

LINK = (f'<!--link--><a class="tlink" href="{TOKUSHU}"><span class="tlink__en en">HAPPY BAG 2027</span>'
        '<span class="tlink__t">新春福袋2027 全7種</span><span class="tlink__go">特集ページを見る ›</span></a><!--/link-->')

for name, sets in [('osama.html', KING_SETS), ('mogu.html', [MOGU_SET])]:
    p = os.path.join(ROOT, name); s = open(p).read()
    s = re.sub(r'\n    <!--more-->.*?<!--/more-->', '', s, flags=re.S)
    s = re.sub(r'<!--allA-->.*?<!--/allA-->', '', s, flags=re.S)
    s = re.sub(r'(<div class="item">\s*<div class="ph"[^>]*><img src="images/([\w-]+)\.jpg"[^>]*></div>\s*<div>.*?</div>\s*</div>)', item_more, s, flags=re.S)
    if name == 'osama.html':
        for st, sec in zip(sets, ['b03', 'b04']):
            s = re.sub(rf'(<section class="blk[^"]*" id="{sec}">.*?<div class="price">.*?</div>\s*</div>)', lambda m: m.group(1) + '\n  ' + allA(st), s, count=1, flags=re.S)
    else:
        s = re.sub(r'(<section class="blk[^"]*" id="b02">.*?<div class="price">.*?</div>\s*</div>)', lambda m: m.group(1) + '\n  ' + allA(sets[0]), s, count=1, flags=re.S)
        s = re.sub(r'\s*<ul class="ab__list" style="margin:22px 0 0;font-size:16px">.*?</ul>', '', s, flags=re.S)
    s = re.sub(r'<a class="bnr".*?</a>', LINK, s, flags=re.S)
    s = re.sub(r'<!--link-->.*?<!--/link-->', LINK, s, flags=re.S)
    open(p, 'w').write(s)
    print(name, s.count('<!--more-->'), s.count('<!--allA-->'))
