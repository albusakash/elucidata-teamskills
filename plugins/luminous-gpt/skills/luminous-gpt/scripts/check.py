#!/usr/bin/env python3
"""Luminous GPT checker (beta). Measures what can be measured. It does not judge taste: score that yourself with references/critique.md.

  python3 check.py folder            checks a folder made by make.py
  python3 check.py --image a.png --box x,y,w,h --ink "#1B1726" [--large]
                                     worst-spot contrast behind text in any PNG that has no text in that box

Exit code 1 if anything is a Must fix. Python 3.8+, no extra packages.
"""
import argparse,json,os,re,struct,sys,zlib
def png(path):
    b=open(path,'rb').read()
    if b[:8]!=b'\x89PNG\r\n\x1a\n':sys.exit('%s is not a PNG.'%path)
    i=8;d=b''
    while i<len(b):
        n,t=struct.unpack('>I4s',b[i:i+8]);x=b[i+8:i+8+n];i+=n+12
        if t==b'IHDR':w,h,dep,ct,_,_,il=struct.unpack('>IIBBBBB',x)
        elif t==b'IDAT':d+=x
    if dep!=8 or ct not in(2,6) or il:sys.exit('Save %s as a normal 8-bit RGB or RGBA PNG first.'%path)
    c=3 if ct==2 else 4;r=zlib.decompress(d);st=w*c;p=bytearray(st);rows=[];k=0
    for _ in range(h):
        f=r[k];l=bytearray(r[k+1:k+1+st]);k+=st+1
        if f==1:
            for j in range(c,st):l[j]=(l[j]+l[j-c])&255
        elif f==2:l=bytearray((a+q)&255 for a,q in zip(l,p))
        elif f==3:
            for j in range(st):l[j]=(l[j]+(((l[j-c] if j>=c else 0)+p[j])>>1))&255
        elif f==4:
            for j in range(st):
                a=l[j-c] if j>=c else 0;q=p[j];e=p[j-c] if j>=c else 0;v=a+q-e;pa,pb,pc=abs(v-a),abs(v-q),abs(v-e);l[j]=(l[j]+(a if pa<=pb and pa<=pc else q if pb<=pc else e))&255
        rows.append(l);p=l
    return w,h,c,rows
LIN=[(v/255)/12.92 if v/255<=.03928 else ((v/255+.055)/1.055)**2.4 for v in range(256)]
def lum(r,g,b):return .2126*LIN[r]+.7152*LIN[g]+.0722*LIN[b]
def worst(img,box,ink):
    w,h,c,rows=img;x,y,W,H=box;L=lum(*ink);v=[]
    for j in range(max(0,int(y)),min(h,int(y+H)+1)):
        l=rows[j]
        for i in range(max(0,int(x)),min(w,int(x+W)+1)):
            k=lum(l[i*c],l[i*c+1],l[i*c+2]);v.append((max(k,L)+.05)/(min(k,L)+.05))
    v.sort();return v[len(v)//200] if v else 21
def rgb(s):
    if s.startswith('#'):s=s[1:];return tuple(int(s[i:i+2],16) for i in(0,2,4))
    return tuple(int(float(x)) for x in re.findall(r'[\d.]+',s)[:3])
LIMIT={'portrait':(8,15,35),'square':(8,15,35),'story':(8,15,25),'header':(9,12,0),'deck':(8,20,40),'a4':(10,25,70)}
KEEP={'AI','DNA','RNA','Polly','KG','Scout','Xtract','Pipelines','Omix','Lens','Atlas','Elucidata','LinkedIn','Holi','Christmas','New','Year','Republic','Day','Diwali','R&D','I','Gene','Figma'}
def main():
    a=argparse.ArgumentParser();a.add_argument('folder',nargs='?');a.add_argument('--image');a.add_argument('--box');a.add_argument('--ink',default='#1B1726');a.add_argument('--large',action='store_true');a=a.parse_args()
    if a.image:
        v=worst(png(a.image),[float(x) for x in a.box.split(',')],rgb(a.ink));need=3 if a.large else 4.5
        if v<1.35:sys.exit('That box seems to contain the text itself. Pick an empty spot right beside the text, with the same background.')
        print('Worst spot %.1f:1. Needs %s:1. %s'%(v,need,'Pass' if v>=need else 'Must fix'));sys.exit(v<need)
    if not a.folder:sys.exit(__doc__)
    R=json.load(open(os.path.join(a.folder,'report.json'),encoding='utf-8'));fmt=R['format'];W,H=R['canvas'];M=R['margin'];mn=R['min'];hl,sl,bl=LIMIT[fmt];doc=fmt=='a4';must=0;total=[]
    for n,s in enumerate(R['slides']):
        F=[];add=lambda lv,where,what,fix:F.append((lv,where,what,fix));img=png(os.path.join(a.folder,s['blank']));T=s['texts'];d=s['slide'];words=lambda t:len(re.findall(r"\S+",t));q=lambda t:'“%s”'%(t['text'][:34]+('…' if len(t['text'])>34 else ''));low=21
        for t in T:
            if t['size']<mn-.6:add('Must fix',q(t),'text is %.0f px, below the %.0f px minimum'%(t['size'],mn),'make it bigger or cut words')
            if t['font'] not in('Space Grotesk','Inter','JetBrains Mono'):add('Must fix',q(t),'font is '+t['font'],'use Space Grotesk, Inter or JetBrains Mono')
            if t['x']<M-3 or t['y']<M-14 or t['x']+t['w']>W-M+3 or t['y']+t['h']>H-M+16:add('Must fix',q(t),'text crosses the %d px margin'%M,'shorten it, or split the slide')
            if t['box']:
                x,y,w,h=t['box']
                if t['y']<y+8 or t['y']+t['h']>y+h-8 or t['x']+t['w']>x+w-8:add('Must fix',q(t),'text does not fit its card','cut words or use fewer rows')
            v=worst(img,[t['x']/2,t['y']/2,t['w']/2,t['h']/2],rgb(t['colour']));low=min(low,v);need=3 if t['size']>=(24 if doc else 40) else 4.5
            if v<need:add('Must fix',q(t),'contrast is %.1f:1 at the worst spot, needs %s:1'%(v,need),'move it to a calmer area or darken it')
            if d.get('style') in('dots','shape','focus') and t['role'] not in('counter',):
                W2,H2,ch,rw=img;bs=n2=0
                for j in range(max(0,int(t['y']/2)),min(H2,int((t['y']+t['h'])/2)),3):
                    for i in range(max(0,int(t['x']/2)),min(W2,int((t['x']+t['w'])/2)),3):n2+=1;bs+=min(rw[j][i*ch:i*ch+3])<224
                if n2 and bs/n2>.08:add('Should fix',q(t),'%d%% of this text sits on the drawing'%(100*bs/n2),'move the drawing with "at", or shorten the text')
            if d.get('style')=='dots' and t['role'] in('headline','support') and fmt in('portrait','square','story'):
                W2,H2,ch,rw=img;x0,x1,y0,y1=int(t['x']/2),int((t['x']+t['w'])/2),int((t['y']+t['h'])/2),int((t['y']+t['h'])/2)+20;near=sum(min(rw[j][i*ch:i*ch+3])<190 for j in range(y0,min(H2,y1),2) for i in range(max(0,x0),min(W2,x1),2))
                nxt=any(r is not t and r['y']>=t['y']+t['h']-9 and r['y']<t['y']+t['h']+50 for r in T)
                if near>6 and not nxt:add('Should fix',q(t),'the drawing comes closer than 40 px','move the drawing with "at", or shorten the text')
            if t['orphan'] and t['role'] in('headline','support') and len(t['orphan'])<9:add('Suggestion',q(t),'the last word “%s” sits alone'%t['orphan'],'set textWidth or adjust the words with the owner')
            if t['role']=='headline':
                k=words(t['text'])
                if k>hl:add('Should fix',q(t),'headline has %d words, the guide is %d'%(k,hl),'offer a shorter one, and let the person decide')
                w=[x for x in re.findall(r"[A-Za-z&]+",t['text'])[1:] if len(x)>3]
                if len(w)>2 and sum(x[0].isupper() and x not in KEEP for x in w)>len(w)/2:add('Should fix',q(t),'looks like Title Case','use sentence case, unless these are names')
            lim=bl if d.get('style') in('glass','plain','doc-page') else sl+5
            if t['role']=='support' and lim and words(t['text'])>lim:add('Should fix',q(t),'supporting text has %d words, the guide is %d'%(words(t['text']),lim),'cut it or split the slide')
        if len(d.get('rows') or d.get('items') or [])>5:add('Should fix','List','%d rows in one card'%len(d.get('rows') or d.get('items')),'use up to five, or split the slide')
        body=sum(words(t['text']) for t in T if t['role'] in('support','row','row-note','detail'))
        if not doc and body>bl+15:add('Should fix','Slide text','%d words of text, the guide is about %d'%(body,bl),'split it into two slides')
        for i,p in enumerate(T):
            for r in T[i+1:]:
                if 'number' in(p['role'],r['role']):continue
                if min(p['x']+p['w'],r['x']+r['w'])-max(p['x'],r['x'])>4 and min(p['y']+p['h'],r['y']+r['h'])-max(p['y'],r['y'])>6:add('Must fix',q(p),'overlaps '+q(r),'shorten one of them')
        sizes=sorted({round(t['size']) for t in T if t['role'] not in('counter','page')});hd=[t['size'] for t in T if t['role']=='headline'];bd=[t['size'] for t in T if t['role'] in('support','row-note','body') and t['font']=='Inter']
        if len(sizes)>(6 if doc else 4):add('Should fix','Type','%d text sizes: %s'%(len(sizes),', '.join(map(str,sizes))),'use four at most')
        if hd and bd and hd[0]<1.95*max(bd):add('Should fix','Type','headline is less than twice the body size','raise the headline or lower the body')
        w,h,c,rows=img;e=t0=0
        for j in range(0,h,4):
            l=rows[j]
            for i in range(0,w,4):
                r,g,b=l[i*c],l[i*c+1],l[i*c+2];t0+=1;inT=any(t['x']/2-6<=i<=(t['x']+t['w'])/2+6 and t['y']/2-6<=j<=(t['y']+t['h'])/2+6 for t in T);e+=(not inT and min(r,g,b)>=226)
        e=100*e/t0
        if d.get('style') in('dots','shape','outline','plain') and e<(20 if d.get('style')!='dots' else 25):add('Should fix','Space','only about %d%% of the frame is empty'%e,'make the drawing smaller, or move it further off the edge')
        if d.get('style')=='dots' and any(k in d for k in('family','over','rows','items')):add('Must fix','Toolkit','data dots are mixed with a card or colour','pick one toolkit for this frame')
        must+=sum(f[0]=='Must fix' for f in F);total.append(d.get('style'));print('\n%d. %s  ·  %s  ·  contrast %.1f:1 or better  ·  %d%% empty'%(n+1,s['file'],d.get('style'),low,e))
        for f in sorted(F,key=lambda f:('Must fix','Should fix','Suggestion').index(f[0])):print('   %s · %s: %s. Fix: %s.'%f)
        if not F:print('   No problems measured.')
    if R.get('set',True) and len(total)>=4 and fmt in('portrait','square','story') and 'deep' not in total:print('\nShould fix · Set: no deep slide. Every carousel needs at least one for rhythm.')
    if R.get('set',True) and len(total)>=3 and fmt in('portrait','square') and total[0] not in('dots','shape','deep','frost'):print('\nSuggestion · Set: open with data dots, a shape or a deep slide.')
    print('\n%s Now look at every image yourself, also at phone size, and score it with references/critique.md.'%('%d Must fix.'%must if must else 'Nothing blocks it.'));sys.exit(1 if must else 0)
if __name__=='__main__':main()
