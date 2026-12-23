#!/usr/bin/env python3
"""Luminous GPT renderer (beta). Turns a short JSON brief into finished images. No Figma needed.

  python3 make.py brief.json --out folder [--scale 1] [--pdf] [--keep-html]

Needs Python 3.8+ and Google Chrome, Edge or Chromium. See references/make.md for the brief format.
Writes one PNG per slide, plus report.json, which check.py reads.
"""
import argparse,base64,html,json,os,re,shlex,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));ASSETS=os.path.join(HERE,'..','assets')
V=json.load(open(os.path.join(ASSETS,'values.json'),encoding='utf-8'))
def c(name):
    if name.startswith('#'):return name
    k,s=name.split('/');return V['ramps'][k][s]
def rgba(name,a):
    h=c(name).lstrip('#');return 'rgba(%d,%d,%d,%s)'%(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),a)
def find_chrome():
    env=os.environ.get('CHROME')
    if env and os.path.exists(env):return env
    for p in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge','/Applications/Chromium.app/Contents/MacOS/Chromium',
              os.path.expandvars(r'%ProgramFiles%\Google\Chrome\Application\chrome.exe'),os.path.expandvars(r'%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe'),os.path.expandvars(r'%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe'),os.path.expandvars(r'%LocalAppData%\Google\Chrome\Application\chrome.exe')]:
        if os.path.exists(p):return p
    for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser','microsoft-edge'):
        if shutil.which(n):return shutil.which(n)
    sys.exit('No Chrome, Edge or Chromium found. Install one, or set the CHROME variable to its path.')
def esc(s):return re.sub(r'(\w+(?:-\w+)+)',r'<span style="white-space:nowrap">\1</span>',html.escape(str(s or ''))).replace('\n','<br>')
def read(*p):
    with open(os.path.join(ASSETS,*p),encoding='utf-8') as f:return f.read()
def b64(p,mime):
    with open(p,'rb') as f:return 'data:%s;base64,%s'%(mime,base64.b64encode(f.read()).decode())
FONT_CSS=None
def fonts():
    global FONT_CSS
    if FONT_CSS is None:
        F=os.path.join(ASSETS,'fonts');FONT_CSS=''.join("@font-face{font-family:'%s';src:url(%s);font-weight:%s}"%(n,b64(os.path.join(F,f),m),w) for n,f,m,w in(('Space Grotesk','SpaceGrotesk-Variable.ttf','font/ttf','300 700'),('Inter','Inter-Variable.ttf','font/ttf','100 900'),('JetBrains Mono','JetBrainsMono-Regular.woff2','font/woff2','400')))
    return FONT_CSS
FESTIVE={'christmas','holi','republic-day'}
def recolour(svg,shade):
    if shade=='deeper':return svg
    a,b,sh={'warmer':('Cyan','Orange',-2),'cooler':('Pink','Blue',-1)}[shade];A=list(V['ramps'][a].values());B=list(V['ramps'][b].values())
    m={h.upper():B[max(2,min(10,i+sh))] for i,h in enumerate(A)}
    return re.sub(r'#[0-9A-Fa-f]{6}',lambda x:m.get(x[0].upper(),x[0]),svg)
def drawing(name,shade='deeper'):
    p=name if os.path.exists(name) else os.path.join(ASSETS,'drawings',name+'.svg')
    if not os.path.exists(p):sys.exit('No drawing called "%s". Available: %s'%(name,', '.join(sorted(f[:-4] for f in os.listdir(os.path.join(ASSETS,'drawings'))))))
    with open(p,encoding='utf-8') as f:s=f.read()
    return s if os.path.basename(p)[:-4] in FESTIVE else recolour(s,shade)
GROUND='background:radial-gradient(75% 75% at 22% 18%,rgba(255,255,255,.85),rgba(255,255,255,0) 100%),linear-gradient(165deg,#F8F8F8,#fff 62%,#F7F6F9)'
def family(n):
    if n not in V['families'] or not isinstance(V['families'][n],list) or n.endswith('Order'):sys.exit('Colour family "%s" is not one of dawn, clear, bloom, fresh, warm.'%n)
    b,x,y,z=V['families'][n]
    return 'radial-gradient(110%% 90%% at 0 0,%s,%s 100%%),radial-gradient(80%% 70%% at 100%% 35%%,%s,%s 100%%),radial-gradient(100%% 80%% at 100%% 100%%,%s,%s 100%%),%s'%(rgba(x,.95),rgba(x,0),rgba(y,1),rgba(y,0),rgba(z,1),rgba(z,0),c(b))
DEEP='radial-gradient(100%% 80%% at 0 100%%,%s,%s 100%%),radial-gradient(100%% 80%% at 100%% 0,%s,%s 100%%),%s'%(rgba('Pink/500',.8),rgba('Pink/500',0),rgba('Purple/500',.95),rgba('Purple/500',0),c('Purple/800'))
DEEP_FULL='radial-gradient(110%% 90%% at 20%% 10%%,%s,%s 100%%),radial-gradient(100%% 80%% at 100%% 0,%s,%s 100%%),%s'%(rgba('Purple/600',1),rgba('Purple/600',0),rgba('Pink/600',.75),rgba('Pink/600',0),c('Purple/900'))
CORNER='radial-gradient(80%% 45%% at 55%% 0,%s,%s 100%%),radial-gradient(95%% 75%% at 100%% 0,%s,%s 100%%),#fff'%(rgba('Purple/300',.9),rgba('Purple/300',0),rgba('Pink/300',.95),rgba('Pink/300',0))
BASE='''*{margin:0;box-sizing:border-box}html,body{background:#fff}.f{position:relative;overflow:hidden;color:%s;-webkit-font-smoothing:antialiased}.a{position:absolute}
.h{font:400 96px/1.05 "Space Grotesk";letter-spacing:-.02em}.t{font:400 72px/1.08 "Space Grotesk";letter-spacing:-.02em}.s{font:400 48px/1.15 "Space Grotesk";letter-spacing:-.01em}.b{font:400 34px/1.45 Inter;color:%s}.l{font:400 28px/1.2 "JetBrains Mono";letter-spacing:.04em;text-transform:uppercase;color:%s}
.h,.t{text-wrap:balance}.s,.b{text-wrap:pretty}.c{border-radius:28px}.col{display:flex;flex-direction:column}.sh{box-shadow:0 28px 70px -10px rgba(27,23,38,.09)}.w,.w .b,.w .l{color:#fff}svg{display:block}
.glass{border-radius:44px;background:rgba(255,255,255,.5);backdrop-filter:blur(14px) saturate(1.2);-webkit-backdrop-filter:blur(14px) saturate(1.2);box-shadow:0 28px 70px -10px rgba(27,23,38,.09),inset 2px 2px 1px #fff,inset -2px -2px 1px rgba(255,255,255,.75),inset 0 0 22px rgba(255,255,255,.45)}'''%(c('Neutral/950'),c('Neutral/800'),c('Purple/700'))
GLASS_JS='''document.querySelectorAll('.glass').forEach((g,i)=>{const W=g.offsetWidth,H=g.offsetHeight,R=44,B=52,k=document.createElement('canvas');k.width=W;k.height=H;const x=k.getContext('2d'),d=x.createImageData(W,H);
for(let y=0;y<H;y++)for(let u=0;u<W;u++){const px=u+.5-W/2,py=y+.5-H/2,qx=Math.abs(px)-W/2+R,qy=Math.abs(py)-H/2+R,mx=Math.max(qx,0),my=Math.max(qy,0),l=Math.hypot(mx,my),s=-(l+Math.min(Math.max(qx,qy),0)-R);let nx,ny;if(qx>0&&qy>0){nx=mx/(l||1);ny=my/(l||1)}else if(qx>qy){nx=1;ny=0}else{nx=0;ny=1}nx*=Math.sign(px);ny*=Math.sign(py);const t=Math.max(0,Math.min(1,1-s/B)),e=1-Math.sqrt(Math.max(0,1-t*t)),o=(y*W+u)*4;d.data[o]=128-127*nx*e;d.data[o+1]=128-127*ny*e;d.data[o+2]=128;d.data[o+3]=255}
x.putImageData(d,0,0);const n='lg'+i;document.body.insertAdjacentHTML('beforeend',`<svg width=0 height=0 style="position:absolute"><filter id=${n} x=0 y=0 width=${W} height=${H} filterUnits=userSpaceOnUse color-interpolation-filters=sRGB><feImage href="${k.toDataURL()}" x=0 y=0 width=${W} height=${H} result=m /><feGaussianBlur in=SourceGraphic stdDeviation=11 result=b /><feDisplacementMap in=b in2=m scale=120 xChannelSelector=R yChannelSelector=G /></filter></svg>`);g.style.backdropFilter=`url(#${n}) saturate(1.2)`});'''
# a longer headline pushes the drawing down, so they never touch
SHIFT_JS='''const A=document.querySelectorAll('[data-clear]'),Q=document.querySelector('[data-top]');if(A.length&&Q){const y=Q.getBoundingClientRect().bottom+56;A.forEach(a=>{const m=Math.min(300,Math.max(0,y-a.dataset.clear));if(m)a.style.marginTop=m+'px'})};'''
MEASURE_JS='''const F=document.querySelector('.f'),o=F.getBoundingClientRect(),out=[];document.querySelectorAll('[data-t]').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect(),s=getComputedStyle(e),n=[...new Set([...r.getClientRects()].map(q=>Math.round(q.top)))].length;const box=e.closest('.c,.glass');let q=null;if(box){const k=box.getBoundingClientRect();q=[k.left-o.left,k.top-o.top,k.width,k.height]}
let last='';const w=e.textContent.trim().split(/\\s+/);if(w.length>2){const t=[...e.childNodes].filter(x=>x.nodeType===3).pop();if(t){const v=t.textContent.replace(/\\s+$/,''),i=v.lastIndexOf(' ');if(i>0){const z=document.createRange();z.setStart(t,i+1);z.setEnd(t,v.length);const y=z.getBoundingClientRect().top;z.setStart(t,Math.max(0,v.lastIndexOf(' ',i-1)+1));z.setEnd(t,i);if(z.getBoundingClientRect().top<y-4)last=v.slice(i+1)}}}
out.push({role:e.dataset.t,text:e.textContent.trim(),x:b.left-o.left,y:b.top-o.top,w:b.width,h:b.height,size:parseFloat(s.fontSize),font:s.fontFamily.split(',')[0].replace(/"/g,''),weight:+s.fontWeight,colour:s.color,caps:s.textTransform==='uppercase',lines:n,orphan:last,box:q})});document.documentElement.setAttribute('data-report',encodeURIComponent(JSON.stringify(out)));'''
def txt(cls,role,s,style='',tag='div'):return '' if not s else '<%s class="%s" data-t="%s" style="%s">%s</%s>'%(tag,cls,role,style,esc(s),tag)
def logo(kind,x,y,w,h=None):return '<div class="a" data-logo style="left:%dpx;top:%dpx;width:%dpx">%s</div>'%(x,y,w,re.sub(r'width="[\d.]+" height="[\d.]+"','width="%d"'%w,read('logos',kind+'.svg'),count=1))
# Where a 1080 x 1350 drawing sits: x, y, scale. Drawings end at their own edges, so an edge must stay outside the frame or be faded.
GROUP={'cell':'right','dna':'right','graph-left':'left','christmas':'tree'}
PLACE={'portrait':{'*':(0,0,1)},
 'square':{'right':(150,-190,1),'left':(0,-60,1),'tree':(173,85,.68),'*':(0,-5,1)},
 'story':{'right':(-324,165,1.3),'left':(0,165,1.3),'tree':(0,300,1),'*':(-162,165,1.3)},
 'header':{'right':(330,-480,.86),'tree':(525,-10,.62),'*':(535,-206,.62)},
 'deck':{'right':(790,-330,1.06),'tree':(780,-30,1.12),'*':(790,-432,1.12)}}
# how far down, in the drawing, the space for the headline ends
CLEAR={'cell':470,'dna':640,'graph-left':555,'graph-centred':500,'new-year':510,'holi':600,'republic-day':560}
def art(svg,fmt,at=None,name='',mask='',long=False):
    P=PLACE.get(fmt,PLACE['portrait']);x,y,k=P.get(GROUP.get(name,'*'),P['*']);at=at or {};x,y,k=at.get('x',x),at.get('y',y),at.get('scale',k)
    if fmt in('header','deck') and not mask:mask='linear-gradient(90deg,transparent,#000 14%)'
    top='linear-gradient(180deg,transparent 47.6%,#000 58%)' if name=='dna' else '';mask=mask+','+top if mask and top else mask or top
    auto='' if at or fmt in('header','deck') else ' data-clear="%s"'%(y+(390 if name=='cell' and long else CLEAR.get(name,560))*k)
    return '<div class="a" data-art'+auto+' style="left:0;top:0;width:1080px;height:1350px;transform-origin:0 0;transform:translate(%spx,%spx) scale(%s);%s">%s</div>'%(x,y,k,'-webkit-mask-image:%s;mask-image:%s;-webkit-mask-composite:source-in;mask-composite:intersect'%(mask,mask) if mask else '',svg.replace('<svg ','<svg style="overflow:visible" ',1))
def lin(a,b,d='180deg'):return 'linear-gradient(%s,%s,%s)'%(d,c(a),c(b))
def shape(kind,W,H,fmt):
    P=[];circ=lambda x,y,z,bg,ex='':P.append('<div class="a" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx;border-radius:50%%;background:%s;%s"></div>'%(x-z/2,y-z/2,z,z,bg,ex));wide=fmt in('deck','header')
    if kind=='target':
        k=H/1080*.95 if wide else 1;cx,cy=(W-W*.055,H*.76) if wide else (W-60,H-140)
        for z,a,b in((1500,'Purple/100','Purple/200'),(1160,'Purple/200','Purple/300'),(820,'Purple/400','Purple/600'),(480,'Purple/700','Purple/900'),(190,'Pink/300','Pink/500')):circ(cx,cy,z*k,lin(a,b,'135deg'))
    elif kind=='link':
        z=H*.62 if wide else 700;y=H*.56 if wide else H-440;x1,x2=(W*.62,W*.62+z*.7) if wide else (290,780);circ(x1,y,z,lin('Purple/700','Purple/300','135deg'));circ(x2,y,z,lin('Cyan/300','Cyan/500','135deg'),'mix-blend-mode:multiply')
    elif kind=='evidence':
        n=((280,'Purple/100','Purple/200'),(400,'Purple/200','Purple/300'),(540,'Purple/300','Purple/500'),(760,'Pink/400','Purple/700'));k=H/1350 if not wide else H/1080*1.15;x0=W*.52 if wide else 76;w=((W-x0-W*.05)/4-W*.0125) if wide else 214;gap=W*.0125 if wide else 24
        for i,(h,a,b) in enumerate(n):h*=k;P.append('<div class="a" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx;border-radius:%gpx %gpx 0 0;background:%s"></div>'%(x0+i*(w+gap),H-h,w,h,w/2,w/2,lin(a,b)))
    elif kind=='candidate':
        rows=5;cols=6;step=162 if not wide else H*.17;z=116/162*step;x0=134 if not wide else W-cols*step-W*.03+step/2;y0=(H-772) if not wide else (H-(rows-1)*step)/2
        for r in range(rows):
            for q in range(cols):
                on=(r,q)==(2,4);circ(x0+q*step,y0+r*step,z*1.28 if on else z,lin('Pink/300','Purple/600','135deg') if on else c('Neutral/200'))
    else:sys.exit('Shape "%s" is not one of target, link, evidence, candidate.'%kind)
    return ''.join(P)
def slide(d,i,n,fmt,W,H,M,is_set=True):
    st=d.get('style','dots');wide=fmt in('deck','header');L='icon' if d.get('icon') else 'logo';lw={'header':230,'deck':280}.get(fmt,250);safe=174 if fmt=='story' else 0;top=212+safe;cw=W-2*M;bot=H-M-safe
    out='';bg='background:'+c('Neutral/100');lk='logo-purple';pc=c('Neutral/600');hs='font-size:72px' if fmt=='header' else '';tw=(760 if fmt=='deck' else 500) if wide else (cw if len(d.get('headline') or '')>32 else 820)
    if wide and st in('plain','outline','number','glass'):sys.exit('Slide %d: "%s" is made for portrait, square and story. For %s use dots, shape or deep.'%(i+1,st,fmt))
    if (fmt=='a4')!=(st[:3]=='doc'):sys.exit('Slide %d: a4 uses doc-cover and doc-page, and those two only work in a4.'%(i+1))
    def head(cls='h',width=None,where='top',label=True):
        body=(txt('l','label',d.get('label')) if label else '')+txt(cls,'headline',d.get('headline'),hs if cls=='h' else '')+txt('b','support',d.get('support'),'')
        pos='bottom:%dpx'%(M+safe) if (where=='bottom' or wide) else 'top:%dpx'%top
        return '<div class="a col"%s style="left:%dpx;%s;width:%dpx;gap:28px">%s</div>'%(' data-top' if pos[:3]=='top' else '',M,pos,width or tw,body)
    if st in('dots','frost','focus'):
        bg=GROUND;name=d.get('drawing','dna' if st!='dots' else None)
        if wide and name=='graph-left':name='graph-centred'
        if not name:sys.exit('Slide %d: a dots slide needs a "drawing".'%(i+1))
        g=drawing(name,d.get('shade','deeper'));at=d.get('at') or (None if st=='dots' or wide else {'x':-120,'y':-330+safe,'scale':1.22})
        if st=='dots':out+=art(g,fmt,d.get('at'),name,long=len(d.get('headline') or '')>32)
        elif st=='frost':
            for b,a0,a1,a2,a3 in((0,-1,0,30,48),(5,28,44,52,66),(14,48,62,74,90),(28,68,84,200,201)):
                out+='<div class="a" style="inset:0;-webkit-mask:linear-gradient(200deg,transparent %d%%,#000 %d%%,#000 %d%%,transparent %d%%)"><div style="filter:blur(%dpx);position:absolute;inset:0">%s</div></div>'%(a0,a1,a2,a3,b,art(g.replace('id="b','id="q%db'%b).replace('url(#b','url(#q%db'%b),fmt,at,name))
        else:
            wx,wy,wr=d.get('window',[W*.56,H*.66,min(W,H)*.25]);out+='<div class="a" style="inset:0;filter:blur(17px)">%s</div><div class="a" style="inset:0;clip-path:circle(%dpx at %dpx %dpx);%s">%s</div><div class="a" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:50%%;border:3px solid #fff;box-shadow:0 0 0 1px %s"></div>'%(art(g,fmt,at,name),wr,wx,wy,GROUND,art(g.replace('id="b','id="qb').replace('url(#b','url(#qb'),fmt,at,name),wx-wr,wy-wr,2*wr,2*wr,rgba('Purple/400',.6))
        out+=head(where=d.get('text','bottom' if name=='christmas' else 'top'),cls='t' if name=='christmas' and not wide else 'h',width=d.get('textWidth') or (720 if name=='christmas' else None))
    elif st=='shape':bg=GROUND;out+=shape(d.get('shape','target'),W,H,fmt)+head(width=d.get('textWidth'))
    elif st in('corner','deep') :
        full=d.get('full') and st=='deep';just='space-between' if d.get('kicker') or d.get('label') else 'flex-end';bg='background:'+(DEEP_FULL if full else '#fff' if st=='deep' else c('Neutral/100'));w=' w' if st=='deep' else '';inner=txt('s' if d.get('kicker') else 'l','label',d.get('kicker') or d.get('label'),'' if st=='deep' else 'color:'+c('Neutral/950'))+'<div class="col" style="gap:32px">%s%s%s</div>'%(txt('h','headline',d.get('headline'),hs),txt('s','support',d.get('support')),txt('b','detail',d.get('detail')))
        if full:lk='logo-white';pc='#fff';out+='<div class="a col w" style="left:%dpx;top:%dpx;width:%dpx;bottom:%dpx;justify-content:%s">%s</div>'%(M,top if not wide else M+150,cw,H-bot,just,inner)
        else:out+='<div class="a c col%s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;padding:64px 56px;justify-content:%s;background:%s">%s</div>'%(w,M,top if not wide else M+100,cw,(bot-top) if not wide else H-2*M-100,just,DEEP if st=='deep' else CORNER,inner)
    elif st=='plain':
        rows=''.join('<div class="col" style="flex:1;justify-content:center;gap:10px;%s">%s%s</div>'%('border-top:2px solid '+c('Neutral/200') if k else '',txt('l','row-label',r[0]),txt('s','row',r[1],'font-size:42px')) for k,r in enumerate(d.get('rows',[])))
        out+='<div class="a col" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;gap:56px"><div class="col" style="gap:28px">%s%s</div><div class="c col sh" style="background:#fff;padding:20px 56px;flex:0 1 %dpx">%s</div></div>'%(M,top,cw,bot-top,txt('t','headline',d.get('headline')),txt('b','support',d.get('support')),220*len(d.get('rows',[]))+40,rows)
    elif st=='outline':
        bg='background:radial-gradient(130%% 130%% at 10%% 5%%,#fff,#F2F1F5)'.replace('%%','%');rows=''.join('<div style="flex:1;display:flex;gap:40px;align-items:center;%s"><div class="s" data-t="number" style="color:%s;width:40px">%d</div><div class="col" style="gap:12px">%s%s</div></div>'%('border-top:2px solid '+c('Neutral/200') if k else '',c('Purple/600'),k+1,txt('s','row',r[0]),txt('b','row-note',r[1] if len(r)>1 else '')) for k,r in enumerate(d.get('items',[])))
        out+='<div class="a col" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;gap:88px">%s<div class="c col" style="margin:0 26px 0 67px;height:%dpx;padding:36px 76px;border:4px solid transparent;background:linear-gradient(#F9F9FB,#F9F9FB) padding-box,linear-gradient(135deg,%s,%s,%s) border-box">%s</div></div>'%(M,top+20,cw,bot-top,txt('t','headline',d.get('headline'),'max-width:640px'),max(300,min(740,250*max(1,len(d.get('items',[]))))),c('Purple/600'),c('Pink/400'),c('Orange/300'),rows)
    elif st=='number':
        out+='<div class="a c col" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;padding:56px 56px 60px;justify-content:space-between;background:linear-gradient(180deg,rgba(255,255,255,0) 42%%,#fff 70%%),%s">%s<div class="col" style="gap:44px"><div style="display:flex;align-items:baseline;gap:28px"><div data-t="number" style="font:400 %dpx/.85 \'JetBrains Mono\';letter-spacing:-.03em">%s</div>%s</div>%s</div></div>'%(M,top,cw,bot-top,family(d.get('family','dawn')),txt('s','label',d.get('kicker')),440 if len(str(d.get('number','')))<3 else 300 if len(str(d.get('number','')))<5 else 200,esc(d.get('number')),txt('h','unit',d.get('unit')),txt('b','support',d.get('support'),'font-size:42px;line-height:1.4;color:'+c('Neutral/950')))
    elif st=='glass':
        tx=(txt('t','headline',d.get('headline')),txt('b','support',d.get('support'),'color:'+c('Neutral/950')))
        if d.get('over','shapes')=='shapes':
            z=600;y=top+18;fam=d.get('discs',['Purple/300','Purple/600','Pink/200','Pink/500']);out+='<div class="a" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:50%%;background:%s"></div><div class="a" style="right:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:50%%;opacity:.82;background:%s"></div>'%(M,y,z,z,lin(fam[0],fam[1]),M,y,z,z,lin(fam[2],fam[3]))
            out+='<div class="a glass col" style="left:%dpx;width:%dpx;bottom:%dpx;height:%dpx;padding:60px 56px;gap:28px;justify-content:flex-end">%s%s</div>'%((M,cw,H-bot,bot-(y+364))+tx)
        else:out+='<div class="a c" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s"></div><div class="a glass col" style="left:%dpx;width:%dpx;bottom:%dpx;padding:52px 48px;gap:24px">%s%s</div>'%((M,top,cw,bot-top,family(d.get('family','clear')),M+56,cw-112,H-bot+56)+tx)
    elif st=='doc-cover':
        bg=GROUND;g=drawing(d.get('drawing','cell'),d.get('shade','deeper'));out+=art(g,'portrait',d.get('at') or {'x':0,'y':-130,'scale':.8},mask='linear-gradient(180deg,#000 62%,transparent 90%)')+'<div class="a col" style="left:%dpx;bottom:%dpx;width:600px;gap:20px">%s%s%s</div>'%(M,M,txt('l','label',d.get('label'),'font-size:14px'),txt('t','headline',d.get('headline'),'font-size:52px;line-height:1.05'),txt('b','support',d.get('support'),'font-size:19px;line-height:1.6'));lw=200
    elif st=='doc-page':
        bg='background:#fff';b=txt('l','label',d.get('label'),'font-size:14px')+txt('t','headline',d.get('headline'),'font-size:34px;line-height:1.15')+txt('b','lede',d.get('support'),'font-size:19px;line-height:1.6;color:'+c('Neutral/950'))
        for x in d.get('body',[]):
            k,t=(x if isinstance(x,list) else ['p',x]);b+={'p':txt('b','body',t,'font-size:16px;line-height:1.55'),'h':txt('t','subheading',t,'font:500 24px/1.2 \'Space Grotesk\';margin-top:12px'),'key':'<div class="c col" style="border-radius:6px;background:%s;padding:28px;gap:10px">%s%s</div>'%(c('Purple/50'),txt('l','label',d.get('keyLabel','Key point'),'font-size:14px'),txt('t','subheading',t,'font:500 24px/1.2 \'Space Grotesk\''))}[k]
        out+='<div class="a col" style="left:%dpx;top:%dpx;width:%dpx;gap:20px">%s</div>'%(M,M,cw,b)+'<div class="a" style="left:%dpx;bottom:%dpx;width:24px" data-logo>%s</div><div class="a b" data-t="page" style="right:%dpx;bottom:%dpx;font-size:14px;color:%s">%s</div>'%(M,M-10,re.sub(r'width="[\d.]+" height="[\d.]+"','width="24"',read('logos','icon-purple.svg'),count=1),M,M-10,c('Neutral/600'),esc(d.get('page','')));lk=None
    else:sys.exit('Slide %d: style "%s" is not one of dots, shape, plain, outline, corner, deep, number, glass, frost, focus, doc-cover, doc-page.'%(i+1,st))
    if d.get('product') and st in('dots','shape') and not wide:
        s=read('icons',d['product'][0]+'.svg');out+='<div class="a" style="left:%dpx;bottom:%dpx;display:flex;gap:20px;align-items:center">%s%s</div>'%(M,M,re.sub(r'width="[\d.]+" height="[\d.]+"','width="72" height="72"',s,count=1),txt('b','product',d['product'][1]))
    if lk:out+=logo(lk,M,M+safe if fmt!='story' else 250,lw)
    if n>1 and is_set and fmt in('portrait','square','story') and st[:3]!='doc':out+='<div class="a l" data-t="counter" style="right:%dpx;top:%dpx;color:%s">%d/%d</div>'%(M,(M if fmt!='story' else 250)+16,pc,i+1,n)
    return '<div class="f" style="width:%dpx;height:%dpx;%s">%s</div>'%(W,H,bg,out)
def page(body,js,css=''):return '<!doctype html><meta charset=utf-8><style>%s%s%s</style><body>%s<script>document.fonts.ready.then(()=>{%s})</script>'%(fonts(),BASE,css,body,js)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('brief');ap.add_argument('--out',default='luminous-out');ap.add_argument('--scale',type=float,default=1);ap.add_argument('--pdf',action='store_true');ap.add_argument('--keep-html',action='store_true');a=ap.parse_args()
    B=json.load(open(a.brief,encoding='utf-8'));fmt=B.get('format','portrait')
    if fmt not in V['formats']:sys.exit('Format "%s" is not one of %s.'%(fmt,', '.join(V['formats'])))
    f=V['formats'][fmt];OW,OH=f['size'];k=OW/1080 if fmt=='square' else 1;W,H=round(OW/k),round(OH/k);M=round(f['margin']/k);S=B['slides'];os.makedirs(a.out,exist_ok=True);ch=find_chrome();tmp=tempfile.mkdtemp(prefix='luminous-')
    def run(args,i,t):
        r=subprocess.run([ch,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir='+os.path.join(tmp,'p%d%s'%(i,t)),'--virtual-time-budget=6000']+args,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=90);return r.stdout.decode('utf-8','replace')
    def one(i):
        d=S[i];nm='%02d-%s'%(i+1,re.sub(r'[^a-z0-9]+','-',(d.get('name') or d.get('headline') or d.get('style','slide')).lower())[:40].strip('-'));body=slide(d,i,len(S),fmt,W,H,M,B.get('set',True));glass=SHIFT_JS+(GLASS_JS if 'class="a glass' in body else '');p=os.path.join(tmp,nm+'.html');q=os.path.join(tmp,nm+'-blank.html')
        with open(p,'w',encoding='utf-8') as o:o.write(page(body,glass+MEASURE_JS))
        with open(q,'w',encoding='utf-8') as o:o.write(page(body,glass,'[data-t],[data-logo]{visibility:hidden!important}'))
        png=os.path.join(a.out,nm+'.png');win='--window-size=%d,%d'%(W,H)
        run([win,'--force-device-scale-factor=%s'%(k*a.scale),'--screenshot='+os.path.abspath(png),'file://'+p],i,'a');run([win,'--force-device-scale-factor=0.5','--screenshot='+os.path.join(tmp,nm+'-blank.png'),'file://'+q],i,'b');dom=run([win,'--dump-dom','file://'+p],i,'c')
        m=re.search(r'data-report="([^"]*)"',dom)
        if not m or not os.path.exists(png):sys.exit('Chrome did not finish slide %d. Run it again, or set CHROME to another browser.'%(i+1))
        from urllib.parse import unquote
        shutil.copy(os.path.join(tmp,nm+'-blank.png'),os.path.join(a.out,'.'+nm+'-blank.png'))
        if a.keep_html:shutil.copy(p,os.path.join(a.out,nm+'.html'))
        return {'file':nm+'.png','blank':'.'+nm+'-blank.png','slide':d,'texts':json.loads(unquote(m[1]))}
    with ThreadPoolExecutor(4) as ex:R=list(ex.map(one,range(len(S))))
    if a.pdf:
        # one PDF for everything. White papers keep real, selectable text. Other formats use the finished images.
        if fmt=='a4':pages=''.join(re.sub(r'url\(#b','url(#s%db'%i,slide(d,i,len(S),fmt,W,H,M).replace('id="b','id="s%db'%i)) for i,d in enumerate(S))
        else:pages=''.join('<img style="display:block;width:%dpx;height:%dpx" src="%s">'%(W,H,b64(os.path.join(a.out,r['file']),'image/png')) for r in R)
        z=os.path.join(tmp,'all.html')
        with open(z,'w',encoding='utf-8') as o:o.write(page(pages,'','@page{size:%dpx %dpx;margin:0}.f,img{break-after:page;-webkit-print-color-adjust:exact}'%(W,H)))
        run(['--no-pdf-header-footer','--print-to-pdf='+os.path.abspath(os.path.join(a.out,'all-slides.pdf')),'file://'+z],0,'pdf')
    json.dump({'version':V['version'],'set':B.get('set',True),'format':fmt,'canvas':[W,H],'output':[round(OW*a.scale),round(OH*a.scale)],'scale':k,'margin':M,'min':f['min']/k,'slides':R},open(os.path.join(a.out,'report.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False);shutil.rmtree(tmp,ignore_errors=True)
    for r in R:print(os.path.join(a.out,r['file']))
    if a.pdf:print(os.path.join(a.out,'all-slides.pdf'))
    print('Now run: python3 %s %s'%(shlex.quote(os.path.join(HERE,'check.py')),shlex.quote(a.out)))
if __name__=='__main__':main()
