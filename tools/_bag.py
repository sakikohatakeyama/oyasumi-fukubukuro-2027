import math
def bag(theme, burst, alt, txt):
    # フラットな巾着型（陰影・リボン・水玉なし）。王様＝赤に同色の青海波、MOGU＝コーラルに同色の小さなドット＋タグ
    if theme == 'king':
        body, tone, lip, inner, cord = '#E60012', '#C8000F', '#F21D2C', '#7E000B', '#D9AE52'
        pat = ('<pattern id="pk" width="36" height="18" patternUnits="userSpaceOnUse">'
               + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{tone}" stroke-width="1.6"/>'
                         for cx, cy in [(0,18),(36,18),(18,9)] for r in (16,11,6)) + '</pattern>')
        tag = ''
    else:
        body, tone, lip, inner, cord = '#FF6B5B', '#F25A4A', '#FF8577', '#C2463A', '#3FBFAE'
        pat = ('<pattern id="pk" width="26" height="26" patternUnits="userSpaceOnUse">'
               '<circle cx="6" cy="6" r="3.2" fill="#FFF3E8" opacity=".55"/><circle cx="19" cy="19" r="3.2" fill="#FFF3E8" opacity=".55"/></pattern>')
        tag = ('<path d="M226 258 L262 300" stroke="#3FBFAE" stroke-width="2.5"/>'
               '<g transform="rotate(-12 282 318)"><rect x="248" y="296" width="70" height="40" rx="9" fill="#FFF6EA"/>'
               '<circle cx="258" cy="316" r="4" fill="#FF6B5B"/>'
               '<text x="290" y="322" text-anchor="middle" font-family="Jost, Num, sans-serif" font-weight="600" font-size="17" fill="#2E3550" letter-spacing="1">MOGU</text></g>')
    shape = 'M150 254 C78 266 38 318 36 376 C34 418 58 436 112 437 L264 437 C318 436 342 418 340 376 C338 318 298 266 226 254 Z'
    back = (f'<svg class="bag__back" viewBox="0 0 375 440" aria-hidden="true">'
            f'<path d="M82 210 C130 186 246 186 294 210 Z" fill="{lip}"/>'
            f'<ellipse cx="188" cy="211" rx="106" ry="15" fill="{inner}"/></svg>')
    pleats = ''.join(f'<path d="M{x} 222 L{188+(x-188)*.42:.0f} 250" stroke="{tone}" stroke-width="1.6"/>' for x in (112,138,163,213,238,264))
    front = (f'<svg class="bag__front" viewBox="0 0 375 440" aria-hidden="true"><defs>{pat}'
             f'<clipPath id="bc"><path d="{shape}"/></clipPath></defs>'
             f'<ellipse cx="188" cy="438" rx="150" ry="6" fill="#000" opacity=".08"/>'
             f'<path d="{shape}" fill="{body}"/><rect width="375" height="440" fill="url(#pk)" clip-path="url(#bc)" opacity=".9"/>'
             f'<path d="M82 210 C120 228 158 232 188 232 C218 232 256 228 294 210 L234 254 L142 254 Z" fill="{lip}"/>{pleats}'
             f'<rect x="138" y="244" width="100" height="14" rx="3" fill="{cord}"/>'
             f'<path d="M188 251 C170 232 150 238 160 251 C166 258 178 256 188 251 C198 256 210 258 216 251 C226 238 206 232 188 251Z" fill="none" stroke="{cord}" stroke-width="4" stroke-linejoin="round"/>'
             f'{tag}</svg>')
    return (f'<div class="bag bag--{theme}">{back}<img class="bag__burst" src="images/{burst}" alt="{alt}">{front}'
            f'<div class="bag__txt">{txt}</div></div>')

def bag_price(st, lab=True):
    l = f'<span class="bp__lab">{st["label"]}</span>' if lab else ''
    return (f'<div class="bp">{l}<p class="bp__cnt"><b>{st["count"]}</b>点セット</p>'
            f'<p class="bp__pr"><b>{st["price"]}</b><span>円</span></p></div>')

