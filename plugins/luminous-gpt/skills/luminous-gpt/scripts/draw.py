#!/usr/bin/env python3
"""Luminous GPT drawing tool (beta). Draws new data-dot pictures from a small scene file.

  python3 draw.py scene.json --out my-drawing.svg

Use the finished drawing in a brief: "drawing": "path/to/my-drawing.svg". Scene format: references/data-dots.md.
The canvas is 1080 x 1350. One place is in focus, and everything gets softer the further it sits from it.
Python 3.8+, no extra packages.
"""
import argparse,collections,json,math,os,random,sys
HERE=os.path.dirname(os.path.abspath(__file__));V=json.load(open(os.path.join(HERE,'..','assets','values.json'),encoding='utf-8'));W,H=1080,1350
OPS=(.06,.1,.16,.24,.34,.46,.6,.78,1);LIGHT=(-.532,.725,.435);rad=math.radians
def ramp(name):
    n=name.capitalize()
    if n=='Grey':return [V['ramps']['Neutral'][s] for s in('200','300','300','400','400','500','500')]
    if n=='White':return ['#FFFFFF','#F3F1FA','#E7E5ED','#E7E5ED','#D5D3DB','#B8B6BE','#939199']
    if n not in V['ramps'] or n=='Neutral':sys.exit('Colour "%s" is not one of purple, pink, cyan, blue, green, orange, red, mustard, grey, white.'%name)
    r=list(V['ramps'][n].values());return r[4:11] if n in('Purple','Pink','Cyan') else r[3:10]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(v):
    l=math.sqrt(dot(v,v)) or 1;return tuple(a/l for a in v)
def rot(p,t):
    ax,ay,az=map(rad,t);x,y,z=p;c,s=math.cos(ay),math.sin(ay);x,z=c*x+s*z,-s*x+c*z;c,s=math.cos(ax),math.sin(ax);y,z=c*y-s*z,s*y+c*z;c,s=math.cos(az),math.sin(az);return(c*x-s*y,s*x+c*y,z)
def sphere_points(n,j,R):
    g=math.pi*(3-math.sqrt(5));ph=R.random()*6;sp=j/math.sqrt(n)
    for i in range(n):
        z=1-2*(i+.5)/n;q=math.sqrt(1-z*z);yield norm((q*math.cos(i*g+ph)+R.gauss(0,sp),q*math.sin(i*g+ph)+R.gauss(0,sp),z+R.gauss(0,sp)))
def draw(sc):
    R=random.Random(sc.get('seed',7));cam=sc.get('camera',{});dist,zoom,cx,cy=cam.get('distance',3.3),cam.get('zoom',1180),cam.get('x',540),cam.get('y',865);tilt=cam.get('tilt',[0,0,0]);focus=cam.get('focus',[0,0,0]);sharp,ap=cam.get('sharp',.45),cam.get('blur',.032);L={}
    lvl=lambda coc:(lambda b:0 if b<2 else b)(min(9,round(math.sqrt(max(0,coc)/1.1))))
    def put(order,b,name,col,op,x,y,r):
        if -r<x<W+r and -r<y<H+r:L.setdefault((order,name,b),collections.defaultdict(list))[(min(OPS,key=lambda a:abs(a-op)),col)].append((x,y,r))
    def coc(p,z,qz):return ap*max(0,math.dist(p,focus)-sharp)*zoom/z*(1+.6*max(0,qz))
    def shade(u,extra=0):return max(0,min(6,int(round(5-4.7*max(0,dot(u,LIGHT))-(.4 if u[2]>0 else 0)+(R.random()-.5)*1.1+extra))))
    # dull neighbours, far behind
    for k in sc.get('neighbours',[]):
        cr=ramp(k.get('colour','grey'));b=k.get('blur',5);n=k.get('dots',700);rr=k['r']
        for sh,m in((1,n),(.42,n//3)):
            for u in sphere_points(m,2.2,R):put(-1e6,b,'neighbour',cr[shade(u)],k.get('strength',.4)*(1 if u[2]>0 else .7),k['x']+u[0]*rr*sh,k['y']-u[1]*rr*sh,rr*.075*R.uniform(.7,1.3))
    S=[]
    for k in sc.get('spheres',[]):
        q=rot(k['at'],tilt);z=dist-q[2];S.append(dict(k,X=cx+zoom*q[0]/z,Y=cy-zoom*q[1]/z,s=zoom/z,R=k['r']*zoom/z,z=z,c=coc(k['at'],z,q[2])))
    g=ramp('grey')
    for a,b in sc.get('links',[]):
        A,B=S[a],S[b];n=max(2,int(math.dist(A['at'],B['at'])/.034))
        for i in range(n+1):
            t=i/n;p=tuple(A['at'][j]*(1-t)+B['at'][j]*t for j in range(3));q=rot(p,tilt);z=dist-q[2];X,Y=cx+zoom*q[0]/z,cy-zoom*q[1]/z
            if min(math.hypot(X-A['X'],Y-A['Y'])-A['R'],math.hypot(X-B['X'],Y-B['Y'])-B['R'])<7:continue
            put(-1e5,lvl(A['c']*(1-t)+B['c']*t),'links',g[5],.6,X,Y,3.4*zoom/z/400)
    # geometry: every sphere is a true circle with the same finish
    for i,k in enumerate(S):
        cr=ramp(k.get('colour','purple'));n=max(170,int(k['r']**2*13500*sc.get('density',1)));b=lvl(k['c'])
        for u in sphere_points(n,1.35,R):
            r=.0098*k['s']*R.uniform(.72,1.22);d=k['R']-r;put(-k['z']*1000,b,'sphere-%d'%(i+1),cr[shade(u)],1 if u[2]>0 else .46,k['X']+u[0]*d,k['Y']-u[1]*d,r)
    # living things: shells, cut open towards the viewer, with a slightly uneven outline
    P=[]
    for k in sc.get('shells',[]):
        at=k.get('at',[0,0,0]);n=int(k.get('dots',5900*k['r']**2+700)*sc.get('density',1));op=k.get('open',60);cut=norm(k.get('cut',[-.42,.40,.82]));sq=k.get('stretch',[1,1,1])
        for u in sphere_points(n,2.3,R):
            if op:
                e=math.acos(max(-1,min(1,dot(u,cut))))
                if e<rad(op) and R.random()>math.exp(-(rad(op)-e)/.05):continue
            w=1+.02*k.get('wobble',1)*(math.sin(3*u[0]+1)+.6*math.sin(4*u[1]));P.append((tuple(at[j]+u[j]*sq[j]*(k['r']*w+R.gauss(0,.012)) for j in range(3)),u,ramp(k.get('colour','purple')),R.uniform(.65,1.35)))
    # flowing ribbons
    for k in sc.get('ribbons',[]):
        for _ in range(int(k.get('dots',4600)*sc.get('density',1))):
            s=R.uniform(-2.5,2.5);w=R.uniform(-1,1)*k.get('width',.18)+R.gauss(0,.01 if R.random()<.9 else .045);th=.7*math.sin(1.5*s+.4);f=math.sin(1.45*s+.3);sh=-.55*math.cos(1.45*s+.3)+w*2.2
            P.append(((s,k.get('y',0)+k.get('wave',.26)*f+w*math.cos(th),.6*math.cos(1.2*s-.5)+w*math.sin(th)),norm((-.25+sh*.5,-.25+sh*.9,.9)),ramp(k['colour']),R.uniform(.7,1.4)))
    # streams thrown from one point
    for k in sc.get('streams',[]):
        o=k.get('from',[0,-1.75,0]);a=rad(k['angle'])
        for _ in range(int(k.get('dots',1900)*sc.get('density',1))):
            t=.18+.82*R.random()**.75;q=(t-.18)/.82;sp=k.get('spread',.15);w=sp*(.25+q**1.4)*R.gauss(0,1);w+=.2*math.sin(q*2.6+a*.7)*q;ln=k.get('length',2.4)
            P.append(((o[0]+ln*t*math.cos(a)-w*math.sin(a),o[1]+ln*t*math.sin(a)+w*math.cos(a),k.get('depth',0)*q*1.5+R.gauss(0,sp*(.2+q)*.8)),norm((R.gauss(-.2,.6),R.gauss(.4,.6),R.gauss(.5,.5))),ramp(k['colour']),R.uniform(.55,1.7)*(1.1-.35*q)))
    for p,u,cr,s in P:
        q=rot(p,tilt);z=dist-q[2]
        if z<.3:continue
        uu=rot(u,tilt);r=zoom*.0092*s/z;co=coc(p,z,q[2]);rr=math.hypot(r,.5*co);fade=math.exp(-max(0,-q[2])*.8);b=lvl(co);put((-1e4 if q[2]<0 else 1)*(1+(b if q[2]<0 else b)/10),b,'back' if q[2]<0 else 'front',cr[shade(uu,-1.8*(1-fade))],(r/rr)**1.05*1.15*(.2+.8*fade)*(1 if uu[2]>-.05 else .8),cx+zoom*q[0]/z,cy-zoom*q[1]/z,rr)
    defs=body='';seen=set();n=0
    for o,name,b in sorted(L,key=lambda k:k[0]):
        sd=round(.55*1.1*b*b*.5,1)
        if b and b not in seen:seen.add(b);defs+='<filter id="b%d" x="-300" y="-300" width="1680" height="1950" filterUnits="userSpaceOnUse"><feGaussianBlur stdDeviation="%s"/></filter>'%(b,sd)
        body+='<g id="%s-figma%d"%s>'%(name,round(2*sd),' filter="url(#b%d)"'%b if b else '')
        for (op,col),D in sorted(L[(o,name,b)].items()):
            n+=len(D);body+='<path d="%s" fill="%s" fill-opacity="%s"/>'%(''.join('M%.1f %.1fa%.1f %.1f 0 1 0 %.1f 0a%.1f %.1f 0 1 0 %.1f 0'%(x-r,y,r,r,2*r,r,r,-2*r) for x,y,r in D),col,op)
        body+='</g>'
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none"><defs>%s</defs>%s</svg>'%(defs,body),n
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('scene');a.add_argument('--out',default='drawing.svg');a=a.parse_args();s,n=draw(json.load(open(a.scene,encoding='utf-8')));open(a.out,'w',encoding='utf-8').write(s);print('%s · %d dots · %d KB'%(a.out,n,len(s)//1024));n>18000 and print('That is dense. The ground must show through: lower "density".')
