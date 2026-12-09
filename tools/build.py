# 使い方: python3 tools/build.py  → osama.html / mogu.html（A案）と osama-b.html / mogu-b.html（B案）を書き出す
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def head(title, css):
    links = ''.join(f'<link rel="stylesheet" href="{c}">\n' for c in css)
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
{links}</head>
<body>
<div class="wrap">
'''
FOOT = '</div>\n</body>\n</html>\n'
SWATCH = ''.join(f'<img src="images/m-hole-{c}.jpg" alt="">' for c in ['bk','br','cpk','lgn','nv','or','rbl','re','tbl','ye'])

def yen_txt(it):
    return '非売品' if it['yen'] is None else f'{it["yen"]}円'

# =========================================================== B案
def b_all(st, items):
    n = len(st['items'])
    lis = ''
    for i, k in enumerate(st['items'], 1):
        it = items[k]
        lis += f'<li><span class="all__no">{i}</span><img src="images/{it["img"]}.jpg" alt=""><p class="all__nm">{it["short"]}</p><p class="all__yen">{yen_txt(it)}</p></li>'
    note = f'<p class="all__note">※{st["note"]}</p>' if st['note'] else ''
    return f'''<section class="blk all" id="{st['key']}-all">
  <p class="all__ttl">この<em>{n}</em>点が、<br>全部届いて</p>
  <ul class="all__grid all__grid--{n}">{lis}</ul>
  <div class="all__eq">
    <p class="all__tot">中身の通常価格の合計 <s>{st['total']}</s>円</p>
    <div class="all__arrow"></div>
    <div class="all__pr">
      <span class="loff"><b>{st['off']}<small>%</small></b><span>OFF</span></span>
      <p class="all__price"><b>{st['price']}</b><span>円</span><small>（税込・送料無料）</small></p>
    </div>
  </div>
  {note}
</section>
'''

def b_sethd(st, cap):
    return f'''<section class="blk sethd" id="{st['key']}-hd">
  <p class="sethd__lab">{st['label']}</p>
  <p class="sethd__num"><b>{st['count']}</b><span>点セット</span></p>
  <p class="sethd__cap">{cap}</p>
</section>
'''

def b_items(st, items, swatch_key=None):
    out = ''
    n = len(st['items'])
    for i, k in enumerate(st['items'], 1):
        it = items[k]
        spec = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in it['spec'])
        spec = f'<dl class="itb__spec">{spec}</dl>' if spec else ''
        sw = f'<div class="swatch">{SWATCH}</div><p class="swatch-cap">10色のうち、どれか1色が入ります。</p>' if k == swatch_key else ''
        yen = '<b class="ns">非売品</b>' if it['yen'] is None else f'<b>{it["yen"]}<span>円</span></b>'
        out += f'''<section class="blk itb" id="{st['key']}-{i:02d}">
  <div class="itb__pic"><img src="images/{it['img']}.jpg" alt="{it['name']}"><span class="itb__no">{i:02d}<small>/ {n:02d}</small></span></div>
  <div class="itb__body">
    <h3 class="itb__name">{it['name']}</h3>
    <p class="itb__sub">{it['sub']}</p>
    <p class="itb__desc">{it['desc']}</p>
    {sw}{spec}
    <p class="itb__yen"><span>定価（税込）</span>{yen}</p>
  </div>
</section>
'''
    return out

def b_lh(en, ttl):
    return f'<div class="lh"><span class="lh__en">{en}</span><h2 class="lh__ttl">{ttl}</h2></div>'

def b_info():
    rows = ''.join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in INFO)
    return f'<section class="blk blk--dark" id="info">{b_lh("INFORMATION","販売のご案内")}<dl class="linfo">{rows}</dl></section>\n'

def b_caution(lst):
    lis = ''.join(f'<li>{x}</li>' for x in lst)
    return f'<section class="blk" id="notice">{b_lh("NOTICE","ご購入前に<br>ご確認ください")}<ul class="lcau">{lis}</ul></section>\n'

def b_link():
    return f'''<section class="blk blk--zou2" id="link">
  <a class="llink" href="{TOKUSHU}"><span class="llink__en">HAPPY BAG 2027</span><p class="llink__t">新春福袋2027 全7種</p><p class="llink__s">王様の福袋・MOGU 福袋・今治タオルの福袋（A・C・D）・THE PILLOW 福袋</p><span class="llink__go">ラインナップを見る</span></a>
  <p class="lfoot">{OFF_NOTE}</p>
</section>
'''

def build_b_osama():
    A, B = KING_SETS
    I = KING_ITEMS
    h = head('王様の福袋 2027｜商品ページ（B案）', ['lux.css'])
    h += f'''<section class="blk lfv" id="fv">
 <div class="lfv__frame">
  <p class="lfv__en">THE KING'S HAPPY BAG 2027</p>
  <p class="lfv__sub">新春福袋</p>
  <h1 class="lfv__ttl"><span class="gold-t">王様の福袋</span></h1>
  <div class="lfv__pic"><img src="images/o-fv.jpg" alt="王様の抱き枕を抱いてくつろぐ女性"><span class="lfv__seal">数量<br>限定</span></div>
  <p class="lfv__lead">王様シリーズが入った福袋。<br><b>A・B</b>の2種類から選べます</p>
  <div class="lfv__sets">
   <div class="fset"><p class="fset__lab">福袋A</p><p class="fset__cnt"><b>3</b><span>点セット</span></p><p class="fset__tot">中身の通常価格の合計<br><s>17,660</s>円</p><p class="fset__pr"><b>6,666</b><span>円</span></p><span class="fset__off">62<small>%</small>OFF</span></div>
   <div class="fset"><p class="fset__lab">福袋B</p><p class="fset__cnt"><b>5</b><span>点セット</span></p><p class="fset__tot">中身の通常価格の合計<br><s>22,710</s>円</p><p class="fset__pr"><b>11,111</b><span>円</span></p><span class="fset__off">51<small>%</small>OFF</span></div>
  </div>
  <ul class="lfv__meta"><li><b>送料無料</b>離島なども無料</li><li><b>数量限定</b>なくなり次第終了</li></ul>
  <p class="lfv__date"><span class="cg">2027.1.1</span>（金）<span class="cg">0:00</span> 販売スタート</p>
  <p class="lfv__note">価格はすべて税込です。〜1月15日（金）9:59まで</p>
 </div>
</section>
<section class="blk" id="pick">
 {b_lh("CHOOSE","AとB、<em>2つから</em><br>お選びください")}
 <div class="pick">
  <div class="pick__c"><img src="images/o-a-daki.jpg" alt=""><div><p class="pick__lab">福袋A<span class="cg">3</span>点</p><p class="pick__for">スリムサイズの抱き枕に、骨盤クッションとアイピロー</p><p class="pick__tot">中身の通常価格の合計 17,660円</p><p class="pick__pr"><b>6,666</b><span>円</span><i>62%OFF</i></p></div></div>
  <div class="pick__c"><img src="images/o-b-yume.jpg" alt=""><div><p class="pick__lab">福袋B<span class="cg">5</span>点</p><p class="pick__for">王様の夢枕とMサイズの抱き枕に、小物が3点</p><p class="pick__tot">中身の通常価格の合計 22,710円</p><p class="pick__pr"><b>11,111</b><span>円</span><i>51%OFF</i></p></div></div>
 </div>
 <p class="capc">お買い物かごの「福袋の種類」でAかBをお選びください。</p>
</section>
'''
    h += b_sethd(A, '抱き枕／骨盤クッション／アイピロー') + b_all(A, I) + b_items(A, I)
    h += b_sethd(B, '夢枕／抱き枕／マルチ枕<br>ネックピロー／アイピロー') + b_all(B, I) + b_items(B, I)
    rows = [('抱き枕','<span class="y">スリム</span>','<span class="y">M パイル</span>'),('夢枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('骨盤クッション','<span class="y">●</span>','<span class="n">―</span>'),('マルチ枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('ネックピロー','<span class="n">―</span>','<span class="y">●</span>'),('アイピロー','<span class="y">●</span>','<span class="y">●</span>'),
            ('点数','<span class="cnt cg">3</span>点','<span class="cnt cg">5</span>点'),
            ('価格（税込）','<span class="pr">6,666円<small>62%OFF</small></span>','<span class="pr">11,111円<small>51%OFF</small></span>')]
    tr = ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    h += f'<section class="blk blk--zou2" id="cmp">{b_lh("COMPARE","AとBのちがい")}<table class="lcmp"><thead><tr><th></th><th>福袋A</th><th>福袋B</th></tr></thead><tbody>{tr}</tbody></table><p class="capc">中身の通常価格の合計　A：17,660円／B：22,710円</p></section>\n'
    h += f'''<section class="blk" id="order">{b_lh("HOW TO ORDER","ご注文の方法")}<ol class="lsteps">
<li><span class="n">01</span><div><b>「福袋の種類」を選ぶ</b><p>福袋Aか福袋Bをお選びください。</p><div class="lsel"><div>福袋の種類</div><div>福袋A 6,666円（3点セット）</div><div>福袋B 11,111円（5点セット）</div></div></div></li>
<li><span class="n">02</span><div><b>注意事項を確認する</b><p>「返品・交換・キャンセル不可」「カラー指定不可（当店おまかせ）」で「了承しました」をお選びください。</p></div></li>
<li><span class="n">03</span><div><b>かごに追加して購入</b><p>1月4日（月）以降、順次発送します。</p></div></li></ol></section>
'''
    h += b_info() + b_caution(KING_CAUTION) + b_link() + FOOT
    open(os.path.join(ROOT, 'osama-b.html'), 'w').write(h)

def build_b_mogu():
    S, I = MOGU_SET, MOGU_ITEMS
    h = head('MOGU 福袋 2027｜商品ページ（B案）', ['lux.css'])
    h += f'''<section class="blk lfv" id="fv">
 <div class="lfv__frame">
  <p class="lfv__en">MOGU HAPPY BAG 2027</p>
  <p class="lfv__sub">新春福袋</p>
  <h1 class="lfv__ttl" style="font-size:46px"><span class="gold-t">MOGU 福袋</span><small class="gold-t">MOGU ハッピーバッグ 2027</small></h1>
  <div class="lfv__pic lfv__pic--contain"><img src="images/m-fv.jpg" alt="MOGU 福袋のセット内容"><span class="lfv__seal">数量<br>限定</span></div>
  <p class="lfv__lead">クッションなど、日常で使える<br><b>MOGUのアイテム</b>が入った福袋</p>
  <div class="lfv__sets lfv__sets--one">
   <div class="fset"><p class="fset__cnt"><b>5</b><span>点セット</span></p><p class="fset__tot">中身の通常価格の合計 <s>11,330</s>円</p><p class="fset__pr"><b>5,500</b><span>円（税込）</span></p><span class="fset__off">51<small>%</small>OFF</span></div>
  </div>
  <ul class="lfv__meta"><li><b>送料無料</b>離島なども無料</li><li><b>数量限定</b>なくなり次第終了</li></ul>
  <p class="lfv__date"><span class="cg">2027.1.1</span>（金）<span class="cg">0:00</span> 販売スタート</p>
  <p class="lfv__note">〜1月15日（金）9:59まで</p>
 </div>
</section>
'''
    h += b_sethd(S, 'ホールピロー／スクエアクッション<br>ヒートネックピロー／ボルスター<br>MOGUスタンド').replace('<p class="sethd__lab">MOGU 福袋</p>', '<p class="sethd__lab">MOGU 福袋</p>')
    h += b_all(S, I) + b_items(S, I, swatch_key='hole')
    h += f'<section class="blk blk--zou2" id="pack">{b_lh("PACKAGE","この袋に入って<br>届きます")}<div class="pack2"><img src="images/m-pack.jpg" alt="MOGU ハッピーバッグの袋"><img src="images/m-fv.jpg" alt="5点のセット内容"></div><p class="capc">※写真はイメージです。カラーは当店おまかせです。</p></section>\n'
    h += b_info() + b_caution(MOGU_CAUTION) + b_link() + FOOT
    open(os.path.join(ROOT, 'mogu-b.html'), 'w').write(h)

build_b_osama(); build_b_mogu()
print('B ok')
