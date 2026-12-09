import math
def bag(theme, burst, alt, txt):
    if theme == 'king':
        body, body_d, rim, inner, cord, cord_d, dots = '#E60012', '#B8000E', '#FF5A64', '#8A000C', '#E8BE55', '#A9822F', ''
    else:
        body, body_d, rim, inner, cord, cord_d = '#FF6B5B', '#E2503F', '#FFA99D', '#C2463A', '#FFC23C', '#E0A410'
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" opacity=".9"/>' for x, y in
                       [(64,300),(312,300),(44,352),(332,352),(70,404),(306,404),(110,272),(266,272)])
    back = (f'<svg class="bag__back" viewBox="0 0 375 440" aria-hidden="true">'
            f'<path d="M78 214 C120 176 256 176 298 214 C256 200 120 200 78 214Z" fill="{rim}"/>'
            f'<ellipse cx="188" cy="214" rx="104" ry="17" fill="{inner}"/></svg>')
    folds = ''.join(f'<path d="M{x1} {y1} Q{(x1+x2)/2+4} {(y1+250)/2} {x2} 250" stroke="{body_d}" stroke-width="2" fill="none" opacity=".55"/>'
                    for x1, y1, x2 in [(112,226,156),(140,236,166),(188,242,188),(236,236,210),(264,226,220)])
    front = (f'<svg class="bag__front" viewBox="0 0 375 440" aria-hidden="true">'
             f'<path d="M150 250 C40 262 14 340 30 392 C44 428 110 438 188 438 C266 438 332 428 346 392 C362 340 336 262 226 250Z" fill="{body}"/>'
             f'<path d="M226 250 C336 262 362 340 346 392 C332 428 266 438 220 438 C290 420 318 380 312 330 C306 288 270 262 226 250Z" fill="{body_d}" opacity=".7"/>'
             f'<path d="M150 250 C86 258 52 300 46 344 C70 300 108 272 160 262Z" fill="#fff" opacity=".16"/>'
             f'{dots}'
             f'<path d="M78 214 C114 238 156 244 188 244 C220 244 262 238 298 214 L276 234 C254 246 238 250 228 254 L148 254 C138 250 122 246 100 234Z" fill="{rim}"/>{folds}'
             f'<rect x="140" y="246" width="96" height="13" rx="6.5" fill="{cord}"/>'
             f'<path d="M188 252 C160 226 138 236 146 252 C150 264 172 262 188 252Z M188 252 C216 226 238 236 230 252 C226 264 204 262 188 252Z" fill="{cord}" stroke="{cord_d}" stroke-width="1.5"/>'
             f'<path d="M184 256 C178 276 170 290 162 300 M192 256 C198 276 206 290 214 300" stroke="{cord}" stroke-width="5" stroke-linecap="round" fill="none"/>'
             f'<circle cx="162" cy="302" r="6" fill="{cord}"/><circle cx="214" cy="302" r="6" fill="{cord}"/>'
             f'<circle cx="188" cy="253" r="8" fill="{cord}" stroke="{cord_d}" stroke-width="1.5"/></svg>')
    return (f'<div class="bag bag--{theme}">{back}<img class="bag__burst" src="images/{burst}" alt="{alt}">{front}'
            f'<div class="bag__txt">{txt}</div></div>')

def bag_price(st, lab=True):
    l = f'<span class="bp__lab">{st["label"]}</span>' if lab else ''
    return (f'<div class="bp">{l}<p class="bp__cnt"><b>{st["count"]}</b>点セット</p>'
            f'<p class="bp__pr"><b>{st["price"]}</b><span>円</span></p></div>')

