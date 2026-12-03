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
 'ha':  (84, [("M8 0 H66 Q84 0 84 18 V100",O,SW),("M10 44 V100",S,SW),("M8 0 L84 100",P,SW)]),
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
fx=0+10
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
