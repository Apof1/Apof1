# Profile banner: a flight display that slowly banks. Text becomes outlines, so it looks the same everywhere.
import base64, math, os
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__)); FT={k:TTFont(os.path.join(H,f)) for k,f in dict(b='B612wght700.ttf',r='B612wght400.ttf',m='B612Monowght400.ttf').items()}
ALT={'Ş':'S','ş':'s','ı':'i','ğ':'g','Ğ':'G'}
def text(s,x,y,size,f,fill,anchor='l',ls=0,extra=''):
    t=FT[f]; g=t.getGlyphSet(); c=t.getBestCmap(); k=size/t['head'].unitsPerEm; q=''.join(ALT.get(a,a) if ord(a) not in c else a for a in s); w=sum(g[c[ord(a)]].width*k+ls for a in q)-ls
    x-= {'l':0,'m':w/2,'r':w}[anchor]; p=SVGPathPen(g,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for a in s:
        if a in 'ŞşğĞ' and ord(a) not in c:              # B612 lacks these: base letter + cedilla, or a drawn breve
            z=ALT[a]; wz=g[c[ord(z)]].width*k
            if a in 'Şş': e=g[c[0xB8]]; e.draw(TransformPen(p,(k,0,0,-k,x+wz/2-e.width*k/2,y)))
            else:
                m,h0=x+wz/2,y-size*(.62 if a=='ğ' else .82); d_,t_=size*.15,size*.075
                p.moveTo((m-d_,h0-size*.08)); p.curveTo((m-d_*.7,h0+size*.03),(m+d_*.7,h0+size*.03),(m+d_,h0-size*.08)); p.lineTo((m+d_-t_*.9,h0-size*.08)); p.curveTo((m+d_*.45,h0-size*.02),(m-d_*.45,h0-size*.02),(m-d_+t_*.9,h0-size*.08)); p.closePath()
            a=z
        if a=='ı' and 305 not in c:                                    # no dotless i either: draw i without its dot
            r=DecomposingRecordingPen(g); g[c[105]].draw(r); cs=[[]]
            for op in r.value:
                cs[-1].append(op)
                if op[0] in ('closePath','endPath'): cs.append([])
            tp=TransformPen(p,(k,0,0,-k,x,y)); lo=min((z for z in cs if z),key=lambda z:min(q_[1] for o_ in z for q_ in o_[1] if q_))
            for o_ in lo: getattr(tp,o_[0])(*o_[1])
            x+=g[c[105]].width*k+ls; continue
        n=c[ord(a)]; g[n].draw(TransformPen(p,(k,0,0,-k,x,y))); x+=g[n].width*k+ls
    return f'<path fill="{fill}" {extra} d="{p.getCommands()}"/>'
W_,H_=1200,360; cx,cy,R=960,180,138
def make(dark):
    bg,ink,dim,line=('#0b0f14','#f2f4f7','#8b96a5','#232b36') if dark else ('#f4f6f8','#11161d','#5a6675','#d3dae2')
    ink,dim='#fff','#f1e4d6'                              # over the photo, both themes use light text
    foto=base64.b64encode(open(os.path.join(H,'kapak.jpg'),'rb').read()).decode()
    sky,gnd,yel='#2f7fd0','#8a5a2b','#ffc53d'; o=[]
    A=o.append; A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_} {H_}" role="img" aria-label="Abdullah Tambaş. Drones, embedded systems, computer vision. Ankara.">')
    A('<style>@keyframes roll{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(11deg)}}@keyframes pitch{0%,100%{transform:translateY(-13px)}50%{transform:translateY(15px)}}.r{animation:roll 14s ease-in-out infinite;transform-origin:960px 180px}.p{animation:pitch 9s ease-in-out infinite}@media(prefers-reduced-motion:reduce){.r,.p{animation:none}}</style>')
    A(f'<defs><clipPath id="c"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><clipPath id="k"><rect width="{W_}" height="{H_}" rx="18"/></clipPath><linearGradient id="g"><stop offset="0" stop-color="#0b0805" stop-opacity=".78"/><stop offset=".3" stop-color="#0b0805" stop-opacity=".52"/><stop offset=".45" stop-color="#0b0805" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#k)"><rect width="{W_}" height="{H_}" fill="{bg}"/><image href="data:image/jpeg;base64,{foto}" width="{W_}" height="{H_}" preserveAspectRatio="xMidYMid slice"/><rect width="{W_}" height="{H_}" fill="url(#g)"/></g>')
    A(text('ABDULLAH',64,142,82,'b',ink)); A(text('TAMBAŞ',64,232,82,'b',ink))
    A(text('drones / embedded / computer vision',66,288,25,'r',dim))
    A(f'<g clip-path="url(#c)"><g class="r"><g class="p"><rect x="{cx-260}" y="{cy-420}" width="520" height="420" fill="{sky}"/><rect x="{cx-260}" y="{cy}" width="520" height="420" fill="{gnd}"/><path d="M{cx-260} {cy}H{cx+260}" stroke="#fff" stroke-width="3"/>')
    for d in (-30,-20,-10,10,20,30):
        y=cy-d*3.4; w=46 if d%20==0 else 28
        A(f'<path d="M{cx-w} {y:.0f}H{cx+w}" stroke="#fff" stroke-width="2" opacity=".9"/>')
        if d%20==0: A(text(str(abs(d)),cx-w-8,y+5,14,'m','#fff','r')); A(text(str(abs(d)),cx+w+8,y+5,14,'m','#fff'))
    A('</g>')
    for a in (-60,-45,-30,-20,-10,0,10,20,30,45,60):
        t=math.radians(a-90); l=17 if a%30==0 else 10; A(f'<path d="M{cx+(R-2)*math.cos(t):.1f} {cy+(R-2)*math.sin(t):.1f}L{cx+(R-2-l)*math.cos(t):.1f} {cy+(R-2-l)*math.sin(t):.1f}" stroke="#fff" stroke-width="{3 if a%30==0 else 2}"/>')
    A('</g></g>')
    A(f'<circle cx="{cx}" cy="{cy}" r="{R+4}" fill="none" stroke="{line}" stroke-width="8"/><path d="M{cx} {cy-R+22}l-9 16h18z" fill="{yel}"/>')
    A(f'<path d="M{cx-86} {cy}h50l12 14M{cx+86} {cy}h-50l-12 14" fill="none" stroke="#11161d" stroke-width="10"/><path d="M{cx-86} {cy}h50l12 14M{cx+86} {cy}h-50l-12 14" fill="none" stroke="{yel}" stroke-width="5"/><rect x="{cx-4}" y="{cy-4}" width="8" height="8" fill="{yel}"/></svg>')
    return ''.join(o)
if __name__=='__main__':
  for n,d in (('banner-dark',True),('banner-light',False)): open(os.path.join(H,'..','img',n+'.svg'),'w',encoding='utf8').write(make(d))
