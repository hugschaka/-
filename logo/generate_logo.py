import re
O="url(#orange)"; P="url(#purple)"; S="url(#shared)"; G="url(#haGrad)"
SW=19
# letters: (width, [(path, paint, sw)]) local coords, x left->right, cap 0..100
L = {
 'he':  (70, [("M2 0 H52 Q70 0 70 18 V100",O,SW),("M8 44 V100",O,SW)]),
 'kq':  (70, [("M70 60 V80 Q70 100 50 100 H-24",O,SW),("M2 0 H50 Q70 0 70 20 V80",S,SW),("M12 44 V150",P,SW)]),
 'vav': (20, [("M-4 0 Q12 -2 12 14 V100",S,SW)]),
 'lam': (70, [("M-2 -58 Q10 -66 10 -48 V30 H50 Q70 30 66 52 L48 100",S,SW)]),
 'qof': (70, [("M2 0 H50 Q70 0 70 20 V100",S,SW),("M12 44 V150",P,SW)]),
 'res': (64, [("M2 0 H44 Q64 0 64 20 V100",S,SW)]),
 'ha':  (136, [("M 136.0 -30.1 C 129.2 -25.0 127.1 -14.7 124.0 -5.9 C 120.8 2.9 118.3 4.4 118.3 14.7 C 118.3 23.5 118.8 32.4 120.8 41.2 C 121.9 48.5 119.8 54.4 115.6 57.8 C 112.5 59.6 109.4 57.4 106.2 55.1",G,SW),("M 10.4 32.4 C 12.5 39.7 25.0 47.1 33.3 49.3 C 43.8 51.5 50.0 52.2 53.1 55.1 C 58.3 60.3 57.3 70.6 57.3 79.4 C 57.3 88.2 60.8 92.6 60.4 100.0",G,SW),("M 0.0 -36.8 C 0.4 -25.0 12.5 -14.7 25.0 -9.6 C 35.4 -5.1 50.0 -2.2 70.8 4.4 C 83.3 8.8 91.7 17.6 95.8 26.5 C 100.0 35.3 104.2 44.1 105.2 52.9 C 107.3 67.6 106.7 82.4 110.4 95.6 C 112.5 100.7 118.8 102.9 124.0 104.4",G,SW)]),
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
fx=60
swash=f'<path d="M{fx} 100 C{fx-40} 102 {fx-46} 182 {fx+30} 182 L{total-70} 182 C{total-20} 182 {total+34} 170 {total+30} 120" stroke="url(#swash)" stroke-width="9" />'
dot=''
pad=60
vb=f"{-pad-40} {-66-pad} {total+2*pad+60} {182+66+2*pad}"
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="הכול קורה / קול קורא">
<defs>
<linearGradient id="orange" gradientUnits="userSpaceOnUse" x1="0" y1="-60" x2="0" y2="110"><stop offset="0" stop-color="#FFA23A"/><stop offset="1" stop-color="#FF5E1A"/></linearGradient>
<linearGradient id="purple" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="150"><stop offset="0" stop-color="#9B4DFF"/><stop offset="1" stop-color="#5B1FC9"/></linearGradient>
<linearGradient id="shared" gradientUnits="userSpaceOnUse" x1="{total}" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#FF6A1F"/><stop offset="0.5" stop-color="#C2369E"/><stop offset="1" stop-color="#7A2FF0"/></linearGradient>
<linearGradient id="haGrad" gradientUnits="userSpaceOnUse" x1="136" y1="-30" x2="20" y2="40"><stop offset="0.05" stop-color="#8A3CF5"/><stop offset="0.45" stop-color="#D2479A"/><stop offset="0.9" stop-color="#FF7A1A"/></linearGradient>
<linearGradient id="swash" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{total}" y2="0"><stop offset="0.02" stop-color="#FF7A1A"/><stop offset="0.25" stop-color="#7A2FF0"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient>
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
