import re
O="url(#orange)"; P="url(#purple)"; S="url(#shared)"
SW=19
# letters: (width, [(path, paint, sw)]) local coords, x left->right, cap 0..100
L = {
 'he':  (70, [("M2 0 H52 Q70 0 70 18 V100",O,SW),("M8 44 V100",O,SW)]),
 'kq':  (70, [("M70 60 V80 Q70 100 50 100 H-24",O,SW),("M2 0 H50 Q70 0 70 20 V80",S,SW),("M12 44 V150",P,SW)]),
 'vav': (20, [("M-4 0 Q12 -2 12 14 V100",S,SW)]),
 'lam': (70, [("M-2 -58 Q10 -66 10 -48 V30 H50 Q70 30 66 52 L48 100",S,SW)]),
 'qof': (70, [("M2 0 H50 Q70 0 70 20 V100",S,SW),("M12 44 V150",P,SW)]),
 'res': (64, [("M2 0 H44 Q64 0 64 20 V100",S,SW)]),
 'ha':  (135, [("M 126.2 -27.7 C 122.6 -24.1 122.1 -19.6 124.5 -10.7 C 128.6 3.6 135.7 14.3 136.0 32.1 C 136.0 46.4 128.6 57.1 117.9 61.6 C 113.1 63.0 109.5 62.5 108.3 59.8",P,SW),("M 22.1 13.4 C 27.4 19.6 32.1 25.0 36.9 30.4 C 44.0 35.7 58.3 37.5 65.5 40.2 C 72.6 43.8 73.8 51.8 73.6 60.7 C 72.6 75.0 66.7 85.7 63.6 94.6 Q 62.6 98.2 65.5 100.0",O,SW),("M 0.0 -30.4 C 0.0 -21.4 2.4 -10.7 20.2 -4.5 C 34.5 0.9 51.2 1.8 65.5 3.0 C 79.8 4.5 91.7 8.9 96.4 12.5 C 106.0 21.4 108.3 39.3 107.9 55.4 C 107.1 73.2 109.5 87.5 115.5 94.6 C 122.6 102.7 128.6 107.1 135.0 106.8",O,SW)]),
}
order=['he','kq','vav','lam','qof','vav','res','ha']
gaps =[  20 ,  16 ,  22 , 34 ,  20 ,  20 , 22]
def shift(d,dx):
    toks=re.findall(r'[A-Za-z]|-?\d+\.?\d*',d); r=[]; cmd=None; idx=0
    for t in toks:
        if t.isalpha(): cmd=t; idx=0; r.append(t); continue
        v=float(t)
        if cmd=='H' or (cmd in 'MLQC' and idx%2==0): v+=dx
        r.append(f'{v:g}'); idx+=1
    return ' '.join(r)
# place right-to-left: compute total
total=sum(L[k][0] for k in order)+sum(gaps)
x=total
out=[]
for i,k in enumerate(order):
    w,paths=L[k]; x-=w
    for d,paint,sw in paths:
        out.append(f'<path d="{shift(d,x)}" stroke="{paint}" stroke-width="{sw}"/>')
    if i<len(gaps): x-=gaps[i]
# swash from final letter left leg bottom, curling under and back to the right
fx=65
swash=f'<path d="M{fx} 100 C{fx-40} 102 {fx-46} 182 {fx+30} 182 L{total-70} 182 C{total-20} 182 {total+34} 170 {total+30} 120" stroke="url(#swash)" stroke-width="9" />'
dot=''
pad=60
vb=f"{-pad-40} {-66-pad} {total+2*pad+60} {182+66+2*pad}"
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="הכול קורה / קול קורא">
<defs>
<linearGradient id="orange" gradientUnits="userSpaceOnUse" x1="0" y1="-60" x2="0" y2="110"><stop offset="0" stop-color="#FFA23A"/><stop offset="1" stop-color="#FF5E1A"/></linearGradient>
<linearGradient id="purple" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="150"><stop offset="0" stop-color="#9B4DFF"/><stop offset="1" stop-color="#5B1FC9"/></linearGradient>
<linearGradient id="shared" gradientUnits="userSpaceOnUse" x1="{total}" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#FF6A1F"/><stop offset="0.5" stop-color="#C2369E"/><stop offset="1" stop-color="#7A2FF0"/></linearGradient>
<linearGradient id="swash" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{total}" y2="0"><stop offset="0" stop-color="#7A2FF0"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient>
</defs>
<rect x="{-pad-40}" y="{-66-pad}" width="{total+2*pad+60}" height="{182+66+2*pad}" fill="#fff"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
{swash}
{chr(10).join(out)}
</g>{dot}
</svg>'''
open('/home/user/-/logo/logo.svg','w').write(svg)
print(total)

# ---------- festival edition: "פסטיבל" above, tagline below ----------
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = {
 'pe':  (70, [("M2 0 H50 Q70 0 70 20 V80 Q70 100 50 100 H2",)]+[("M2 0 V40 H26",)]),
 'sam': (70, [("M18 0 H52 Q70 0 70 20 V62 Q70 100 35 100 Q0 100 0 62 V20 Q0 0 18 0 Z",)]),
 'tet': (70, [("M2 0 V68 Q2 100 34 100 H38 Q70 100 70 68 V22 Q70 0 50 0 Q36 0 36 18 V42",)]),
 'yod': (18, [("M0 0 H18 V42",)]),
 'bet': (66, [("M2 0 H46 Q66 0 66 20 V100",),("M-2 100 H76",)]),
 'lam': (64, [("M-2 -40 Q10 -46 10 -30 V30 H44 Q64 30 60 52 L44 100",)]),
}
forder=['pe','sam','tet','yod','bet','lam']; fgap=40
ftot=sum(F[k][0] for k in forder)+fgap*(len(forder)-1)
fx=ftot; fpaths=[]
for k in forder:
    w,ps=F[k]; fx-=w
    for (d,) in ps: fpaths.append(shift(d,fx))
    fx-=fgap
fs=0.44; fw=ftot*fs
fox=(total-fw)/2; foy=-215
fest=f'<g transform="translate({fox:.1f} {foy}) scale({fs})" fill="none" stroke="url(#fest)" stroke-width="{SW*1.25:.1f}" stroke-linecap="round" stroke-linejoin="round">'+''.join(f'<path d="{d}"/>' for d in fpaths)+'</g>'
# flanking strokes
fm=foy+50*fs
flank=(f'<path d="M{fox-30:.1f} {fm:.1f} H{fox-110:.1f}" stroke="#7A2FF0" stroke-width="6" stroke-linecap="round"/>'
       f'<path d="M{fox+fw+30:.1f} {fm:.1f} H{fox+fw+110:.1f}" stroke="#FF7A1A" stroke-width="6" stroke-linecap="round"/>')

def shape(text, fontfile, size, track=0):
    blob=hb.Blob.from_file_path(fontfile); face=hb.Face(blob); font=hb.Font(face)
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font,buf,{})
    tt=TTFont(fontfile); gs=tt.getGlyphSet(); upm=tt['head'].unitsPerEm; names=tt.getGlyphOrder()
    sc=size/upm; x=0; ds=[]
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,x+pos.x_offset*sc,0))
        gs[names[info.codepoint]].draw(tp); ds.append(pen.getCommands())
        x+=pos.x_advance*sc+track
    return ''.join(ds), x-track
TAG='אמנות קהילתית מקומית'
td,tw=shape(TAG,'rubik500.ttf',40,4.5)
tag=f'<path transform="translate({(total-tw)/2:.1f} 262)" d="{td}" fill="#4A1E8C"/>'
top=foy-30; bottom=290
W=total+2*pad+120; H=bottom-top+2*pad
vb=f"{-pad-60} {top-pad} {W} {H}"
svg2=svg.split('<rect')[0].replace(svg.split('viewBox="')[1].split('"')[0],vb).replace('aria-label="הכול קורה / קול קורא"','aria-label="פסטיבל הכול קורה / קול קורא — אמנות קהילתית מקומית"')
svg2=svg2.replace('</defs>',f'<linearGradient id="fest" gradientUnits="userSpaceOnUse" x1="{ftot}" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#FF7A1A"/><stop offset="1" stop-color="#7A2FF0"/></linearGradient></defs>')
body='<rect'+svg.split('<rect',1)[1]
body=re.sub(r'<rect[^>]*/>',f'<rect x="{-pad-60}" y="{top-pad}" width="{W}" height="{H}" fill="#fff"/>',body,count=1)
body=body.replace('</svg>',fest+flank+tag+'</svg>')
open('/home/user/-/logo/logo-festival.svg','w').write(svg2+body)
