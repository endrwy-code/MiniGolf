"""Make A4 mini golf manuals from skeleton-parts.json and MiniGolf-Team-Copy.pdf.
Run with Python, reportlab, numpy, pillow, pypdf and pypdfium2 installed.
Pass --source PATH for a different folder containing both inputs.
"""
import argparse, re, json, math, itertools, sys, os
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from pypdf import PdfReader
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from math import sin,cos,pi,radians
args=argparse.ArgumentParser()
root=Path(__file__).resolve().parents[1]/'for-the-carpenter'/'skeleton'
args.add_argument('--source',type=Path,default=root)
args.add_argument('--output',type=Path,default=root/'print')
args.add_argument('--proof',action='store_true')
args.add_argument('--render',action='store_true')
args=args.parse_args()
src=args.source
data=json.loads((src/'skeleton-parts.json').read_text(encoding='utf-8-sig'))
pdf=PdfReader(src/'MiniGolf-Team-Copy.pdf')
out=args.output
tmp=Path('tmp/pdfs')
out.mkdir(parents=True,exist_ok=True)
if args.render or args.proof:tmp.mkdir(parents=True,exist_ok=True)
T=data['plywood_thickness']
assert T==12 and data['units']=='mm'
holes={h['hole']:h['pieces'] for h in data['holes']}
names={h['hole']:h['name'] for h in data['holes']}
counts={h:Counter(p['letter'] for p in ps) for h,ps in holes.items()}
parts={h:{p['letter']:p for p in ps} for h,ps in holes.items()}
for h,ps in holes.items():
    for i,p in enumerate(ps):
        p['index']=i
        assert p['cut_size']==parts[h][p['letter']]['cut_size']
        assert sorted(np.ptp(p['outline'],axis=0))==sorted(p['cut_size'])
        assert p['cutouts']==parts[h][p['letter']]['cutouts']
    assert f"{len(ps)} pieces" in pdf.pages[h*3].extract_text()
def point(p,u,v,n=0):
    return np.array(p['origin'])+u*np.array(p['U'])+v*np.array(p['V'])+n*np.array(p['N'])
# Reuse the supplied sheet nesting (PDF vector rectangles). Read dimensions
# from the printed labels, never by rounding the size of an artwork rectangle.
def nesting(h):
    page=pdf.pages[h*3]
    raw=page.get_contents().get_data().decode('latin1')
    text=page.extract_text()
    sw,sh=map(int,re.search(r'(\d+) × (\d+) each',text).groups())
    pages=[]
    pattern=r'n ([.\d]+) ([.\d]+) ([.\d]+) ([.\d]+) re B\*'
    for s in re.split(r'\(Sheet \d+\) Tj',raw)[1:]:
        rects=list(re.finditer(pattern,s))
        x0,y0,w0,h0=map(float,rects[0].groups())
        scale=w0/sw
        assert abs(h0/sh-scale)<0.0001
        boxes=[]
        for j,r in enumerate(rects[1:]):
            x,y,w,t=map(float,r.groups())
            sub=s[r.end():rects[j+2].start() if j+2<len(rects) else None]
            m=re.search(r'\(([A-Z])( \\0012)? +(\d+) \\001 (\d+)\)',sub)
            assert m,sub[:130]
            l,pair,a,b=m.groups()
            a,b=int(a),int(b)
            assert max(abs(a*scale-w),abs(b*scale-t))<0.001
            if pair:
                assert l=='D' and h in [1,5] and str(a)+' × '+str(b) in text
            else:
                assert sorted([a,b])==sorted(parts[h][l]['cut_size'])
            boxes.append(((x-x0)/scale,(y0+h0-y-t)/scale,a,b,l,2 if pair else 1))
        pages.append(boxes)
    assert len(pages)==int(re.search(r'(\d+) sheets',text).group(1))
    assert Counter(l for sheet in pages for x,y,a,b,l,n in sheet for _ in range(n))==counts[h]
    for boxes in pages:
        for x,y,w,t,*_ in boxes:
            assert x>=-.01 and y>=-.01 and x+w<=sw+.01 and y+t<=sh+.01
        for (x,y,w,t,*_),(xx,yy,ww,tt,*_) in itertools.combinations(boxes,2):
            assert min(x+w-xx,xx+ww-x,y+t-yy,yy+tt-y)<0.01
    return sw,sh,pages
sheets={h:nesting(h) for h in holes}

W,H=A4
M=35
R=W-M
BW=R-M
fontpath=Path(os.getenv('WINDIR','C:/Windows'))/'Fonts'
for name,f in {'r':'segoeui','b':'segoeuib','s':'seguisb','n':'arialbd'}.items():
    pdfmetrics.registerFont(TTFont(name,str(fontpath/(f+'.ttf'))))
ink='#111315'
grey='#505459'
light='#E8EAEB'
linegrey='#BABEC0'
white='#FFFFFF'
def color(c):
    return colors.HexColor(c) if isinstance(c,str) else colors.Color(c,c,c)
def tw(t,size,style='r'):
    return pdfmetrics.stringWidth(str(t),style,size)
def txt(x,y,t,size=11,style='r',col=ink,align='l',limit=None):
    s=str(t)
    w=tw(s,size,style)
    if limit and w>limit+.1:
        raise ValueError((s,w,limit))
    if align=='c': x-=w/2
    if align=='r': x-=w
    assert x>=6 and x+w<=W-6 and y<H-6,(s,x,y,w)
    c.setFillColor(color(col));c.setFont(style,size)
    c.drawString(x,H-y,s)
def wrap(t,w,size=11,style='r'):
    lines=[]
    for line in t.split('\n'):
        row=''
        for word in line.split(' '):
            if tw((row+' '+word).strip(),size,style)>w:
                if row:lines.append(row)
                row=word
            else:row=(row+' '+word).strip()
        lines.append(row)
    return lines
def para(x,y,t,w,size=11,style='r',lead=None,col=ink):
    for line in wrap(t,w,size,style):
        txt(x,y,line,size,style,col,limit=w)
        y+=lead or size*1.32
    return y
def stroke(x1,y1,x2,y2,width=.65,col=ink,dash=None):
    if dash:c.setDash(dash)
    c.setLineWidth(width);c.setStrokeColor(color(col))
    c.line(x1,H-y1,x2,H-y2)
    if dash:c.setDash([])
def styling(fill,edge,width):
    if fill!=None:c.setFillColor(color(fill))
    if edge!=None:c.setStrokeColor(color(edge)); c.setLineWidth(width)
    return dict(fill=int(fill!=None),stroke=int(edge!=None))
def rect(x,y,w,t,fill=light,edge=None,width=.55):
    c.rect(x,H-y-t,w,t,**styling(fill,edge,width))
def circ(x,y,r,fill=white,edge=ink,width=.8):
    c.circle(x,H-y,r,**styling(fill,edge,width))
def badge(x,y,l,r=8,ts=None):
    ts=ts or r*1.24
    circ(x,y,r,width=.85)
    txt(x,y+ts*.345,l,ts,'n',align='c')
def path(rings,close=True):
    cp=c.beginPath()
    for poly in rings:
        cp.moveTo(poly[0][0],H-poly[0][1])
        for x,y in poly[1:]:cp.lineTo(x,H-y)
        if close:cp.close()
    return cp
def poly(P,fill=white,edge=ink,lw=.6,holes=()):
    c.drawPath(path([P,*holes]),fillMode=0,**styling(fill,edge,lw))
def trail(P,lw=.7,col=ink,dash=None):
    if dash:c.setDash(dash)
    c.drawPath(path([P],False),**styling(None,col,lw))
    if dash:c.setDash([])
def measure(a):
    return str(int(a)) if float(a).is_integer() else str(a)
def dim(x):
    return ' × '.join(map(measure,x))
def begin(label,n,kind='wood'):
    c.setLineJoin(1);c.setLineCap(1)
    c.bookmarkPage('p'+str(n))
    c.addOutlineEntry(label,'p'+str(n),0,False)
    stroke(M,796,R,796,.75)
    txt(M,814,'MINI GOLF',9,'b')
    txt(M+74,814,label,9.4,'s',grey)
    txt(R-38,814,'cm' if kind=='team' else 'mm',10,'b',grey,'r')
    txt(R,814,n,11,'n',align='r')
def head(h,title,sub,number,team=False):
    begin('Hole '+str(h)+'   /   '+title,number,'team' if team else 'wood')
    txt(M,58,'Hole '+str(h),26,'b')
    stroke(M+97,36,M+97,61,1.1)
    txt(M+113,58,title,26,'b')
    txt(R,55,sub,11,'s',grey,'r',limit=BW-195)
    stroke(M,74,R,74,1.8)
def section(y,t,right=''):
    txt(M,y,t,14.3,'b')
    if right:txt(R,y,right,10.2,'s',grey,'r',limit=BW-15-tw(t,14.3,'b'))
def note(y,s,h=28):
    rect(M,y,BW,h,'#F0F1F2')
    rect(M,y,3,h,ink)
    txt(M+12,y+h*.5+3.45,s,10.4,'s',limit=BW-20)
def uvcut(k,n=84):
    u,v=k['u'],k['v']
    if k['shape']=='round':
        r=k['d']/2
        return [(u+r*cos(a*2*pi/n),v+r*sin(a*2*pi/n)) for a in range(n)]
    a,b=k['a']/2,k['b']/2
    return [(u-a,v-b),(u+a,v-b),(u+a,v+b),(u-a,v+b)]
def rings(p):
    # Turn an edge-touching rectangular void into an open notch.
    outer=p['outline']
    inner=[]
    for k in p['cutouts']:
        xy=uvcut(k)
        w,h=np.max(outer,axis=0)
        if k['shape']=='square' and xy[0][0]==0:
            outer=outer[:4]+[xy[i] for i in (3,2,1,0)]
        elif k['shape']=='square' and xy[1][0]==w:
            outer=outer[:2]+[xy[i] for i in (1,0,3,2)]+outer[2:]
        else:inner.append(xy)
    return [outer,*inner]
def extent(P):
    return np.min(P,axis=0),np.max(P,axis=0)
# Fixed orthographic camera. Screen y points down.
az,el=radians(28),radians(39)
cam=np.array([[cos(az),-sin(az),0],[-sin(az)*sin(el),-cos(az)*sin(el),-cos(el)],[-sin(az)*cos(el),-cos(az)*cos(el),sin(el)]])
def project(P):return np.asarray(P)@cam.T
def transform(p,uv,n,delta):
    return np.array([point(p,u,v,n)+delta for u,v in uv])
def area(P):
    return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(P,np.roll(P,-1,axis=0)))
class Face:
    def __init__(self,p,P,fill,voids=(),edge=ink,lw=1):
        self.id=p; self.q=project(P); self.voids=[project(v)[:,:2] for v in voids]
        self.xy=self.q[:,:2]
        self.fill=fill;self.edge=edge;self.lw=lw
        self.lo,self.hi=extent(self.xy)
        self.z=np.linalg.lstsq(np.c_[self.xy,np.ones(len(self.xy))],self.q[:,2],rcond=None)[0]
def solid(p,d,tint=None):
    idx=p['index']
    uv=rings(p)
    front=int(np.dot(cam[2],p['N'])>0)*T
    top,*inner=[transform(p,ring,front,d) for ring in uv]
    shade=0.96 if abs(p['N'][2])>.7 else (0.84 if abs(p['N'][0])>.8 else .90)
    if abs(p['N'][2])>.7 and p['piece'] in ('Bench top','Ball tray'):shade=.93
    faces=[Face(idx,top,shade if tint is None else tint,inner)]
    for j,loop in enumerate(uv):
        base=transform(p,loop,0,d)
        high=transform(p,loop,T,d)
        # Return the actual edge faces, including the inside edge of each hole.
        if area(np.array(loop))<0:
            base=base[::-1];high=high[::-1]
        if j>0:base=base[::-1];high=high[::-1]
        orient=np.sign(np.dot(np.cross(p['U'],p['V']),p['N']))
        rim=[]
        for i in range(len(base)):
            a,b=base[i-1],base[i]
            vec=orient*np.cross(b-a,high[i]-b)
            if np.dot(vec,cam[2])<=1e-8:continue
            if j and len(loop)>8:
                rim.append((i-1,i));continue
            tone=(.66 if j else (.80 if abs(vec[2])<1e-6 else .96))
            faces.append(Face(idx,[a,b,high[i],high[i-1]],tone,lw=.78))
        if rim:
            # A round void has one continuous visible inner wall.
            ix=[i for i in range(len(base)) if (i-1,i) in rim]
            k=next(i for i,n in enumerate(ix) if (n-1)%len(base) not in ix)
            ix=ix[k:]+ix[:k];ix=[ix[0]-1]+ix
            wall=np.vstack((base[ix],high[ix[::-1]]))
            faces.append(Face(idx,wall,.68,lw=.58))
    return faces
def clip(subject,clipper):
    # Convex clipping for depth tests only. Render paths always use the original rings.
    zz=1 if area(clipper)>0 else -1
    P=list(subject)
    for i,b in enumerate(clipper):
        a=clipper[i-1]; dx,dy=b-a
        if not P:return []
        res=[];prev=P[-1];v0=zz*(dx*(prev[1]-a[1])-dy*(prev[0]-a[0]))
        for c0 in P:
            v1=zz*(dx*(c0[1]-a[1])-dy*(c0[0]-a[0]))
            if (v0>0)!=(v1>0):res.append(prev+(c0-prev)*(v0/(v0-v1)))
            if v1>0:res.append(c0)
            v0=v1;prev=c0
        P=res
    return P
def ordered(faces):
    dep=[set() for f in faces]
    for i,f in enumerate(faces):
        for j in range(i):
            g=faces[j]
            if f.id==g.id:
                # The broad face precedes hole linings and edges.
                continue
            if f.lo[0]>=g.hi[0] or f.lo[1]>=g.hi[1] or g.lo[0]>=f.hi[0] or g.lo[1]>=f.hi[1]:continue
            if len(f.xy)>12 or len(g.xy)>12:continue
            xy=clip(f.xy,g.xy) if len(g.xy)<=4 else clip(g.xy,f.xy)
            if len(xy)<3 or abs(area(xy))<.001:continue
            dz=np.dot(np.r_[np.mean(xy,axis=0),1],f.z-g.z)
            if dz>1e-5:dep[i].add(j)
            if dz<-1e-5:dep[j].add(i)
    # Curved inner walls share their parent face's order.
    ids=defaultdict(list)
    for i,f in enumerate(faces):
        ids[f.id].append(i)
    for items in ids.values():
        parent=items[0]
        for i in items[1:]:
            dep[i].add(parent)
            if len(faces[i].xy)>12:
                for j in range(len(dep)):
                    if parent in dep[j] and j not in items:dep[j].add(i)
    remaining=set(range(len(dep)))
    while remaining:
        i=min(remaining,key=lambda k:(len(dep[k]&remaining),faces[k].q[:,2].mean(),k))
        yield faces[i]
        remaining.remove(i)
def offset(h,p):
    # Drawing separation only. No rotations or per-box translations.
    l=p['letter']
    lifts={1:{'A':1320,'C':1140},2:dict.fromkeys('ABCD',1900),
           3:dict.fromkeys('AB',1220),4:dict.fromkeys('ABC',1500),
           5:{'A':1450},6:{'A':1960,'B':1960,'C':2520,'D':1170},
           7:dict.fromkeys('ABC',1410),8:dict.fromkeys('AB',1410)}
    slide={1:390,2:630,3:405,4:500,5:420,6:335,7:485,8:475}
    if l in lifts[h]:return np.array([0.,0.,lifts[h][l]])
    if 'side' in p['piece'].lower():
        v=np.array(p['N'])
        if h==6 and l in ('G','P') and p['origin'][0]<2000:v=-v
        if h==6 and l=='P':return v*155
        if h==6 and l in ('F','E') and v[1]<0:return v*665
        return v*slide[h]
    return np.zeros(3)

def located(ps,h,kind):
    for p in ps:
        d=offset(h,p) if kind=='exploded' else np.zeros(3)
        if kind=='drop' and p['letter']=='A':d=np.array([0,0,530])
        yield p,d
audit=defaultdict(dict)
def view(h,box,kind='finished',labels=False,ps=None,record=None):
    x,y,w,height=box
    if ps is None:ps=holes[h]
    items=list(located(ps,h,kind))
    faces=[f for p,d in items for f in solid(p,d,tint_for(h,p) if kind=='team' else None)]
    if kind=='team':faces+=extras(h)
    faces=list(ordered(faces))
    allxy=np.vstack([f.xy for f in faces])
    a,b=extent(allxy)
    sc=min(w/(b-a)[0],height/(b-a)[1])
    shift=np.array([x+w/2,y+height/2])-(a+b)*sc/2
    xy=lambda p:p*sc+shift
    screen=lambda p:xy(project(p)[...,:2])
    lw=.52 if w<275 else .79
    if kind=='exploded':
        for p,d in items:
            if np.linalg.norm(d)==0:continue
            for i in (0,2):
                v=point(p,*p['outline'][i],0)
                if d[2]>0 and i==2 and h in [2,3,4,7,8]:continue
                stroke(*screen(v),*screen(v+d),.52,.55,[2.7,3.1])
    if kind=='drop':
        for uv in ps[0]['outline']:
            v=point(ps[0],*uv)
            stroke(*screen(v),*screen(v+[0,0,530]),.66,.42,[3,3])
    used=set()
    if labels:
        fac=2; pad=np.array([x-20,y-20])
        mask=Image.new('I',(int((w+40)*fac),int((height+40)*fac)),0)
        cv=ImageDraw.Draw(mask)
    for f in faces:
        pp=xy(f.xy)
        inner=[xy(q) for q in f.voids]
        poly(pp,f.fill,f.edge,lw*f.lw,inner)
        if f.id>=0:used.add(f.id)
        if labels:
            cv.polygon([tuple(s) for s in (pp-pad)*fac],fill=f.id+1)
            for ring in inner:cv.polygon([tuple(s) for s in (ring-pad)*fac],fill=0)
    assert used==set(p['index'] for p in ps)
    if record:
        audit[h][record]=[holes[h][i]['letter'] for i in sorted(used)]
    if labels:
        mat=np.array(mask)
        centers=[]
        for p,d in items:
            i=p['index']
            coords=np.argwhere(mat==i+1)[:,::-1]/fac+pad
            mid=screen(point(p,*np.mean(p['outline'],axis=0),T/2)+d)
            if len(coords)>0:
                target=coords[np.argmin(np.linalg.norm(coords-mid,axis=1))]
            else:
                target=mid
            # Position each callout on the indicated board, away from cutouts.
            u,v=np.max(p['outline'],axis=0)
            def at(f=.5,g=.5):return screen(point(p,u*f,v*g,T/2)+d)
            loc={
            1:{9:(.40,.50),4:(.5,.5)},
            2:{0:(.40,.50),6:(.34,.50),12:(.5,.5),18:(.32,.50),3:(.22,),24:(.76,.68),23:(.24,),25:(.72,.70)},
            3:{3:(.22,),14:(.75,.71),13:(.22,),15:(.74,.71),5:(.26,),6:(.69,),10:(.31,),11:(.76,)},
            4:{0:(.32,.50),10:(.52,.5),20:(.6,.5),3:(.32,),30:(.67,.76),25:(.32,),31:(.60,.75)},
            5:{4:(.22,.5),7:(.42,.37),6:(.29,.41),9:(.74,.47)},
            6:{19:(.35,.5),3:(.22,),6:(.73,.70),22:(.26,),27:(.23,.70),9:(.78,.73),5:(.56,.28),18:(.56,.4),26:(.86,.68),12:(.48,.48),15:(.46,.33),17:(.26,),20:(.72,)},
            7:{3:(.22,),5:(.75,.7),18:(.22,),19:(.73,.71),13:(.28,.5)},
            8:{3:(.22,),12:(.76,.69),11:(.22,),13:(.72,.7)}}[h]
            if h==2:
                for j in (5,11,17):loc[j]=(.25,);loc[j+4]=(.75,)
            if h==7:
                for j,k in [(4,9),(12,16)]:loc[j]=(.25,);loc[k]=(.75,)
            if h==8:loc[5]=(.25,);loc[9]=(.75,)
            if h==4:
                for j in (0,10,20):
                    loc[j+6]=(.29,.5);loc[j+7]=(.73,.5)
                    loc[j+8]=(.69,.5);loc[j+9]=(.29,.5)
                    loc[j+4]=(.5,.5)
                for j in (5,15):loc[j]=(.32,);loc[j+8]=(.68,)
            if i in loc:target=at(*loc[i])
            if h==6 and i==11:target=at(.13,.5)
            if h in (2,3,4,6,7,8) and (i==3 or (h==6 and i in (11,12,22))):
                hid=screen(transform(p,p['outline'],0,d))
                trail([*hid,hid[0]],.65,.2,[2,2])
            if args.proof and len(coords)/4<150:print(h,p['letter'],i,len(coords)//4,*target.astype(int))
            centers.append((i,p['letter'],target,len(coords)/4))
        annotate(h,centers,mat,pad,fac,box)
    if kind=='team':decor(h,screen,sc)
    return screen,sc
def annotate(h,centers,mat,pad,fac,box):
    x,y,w,t=box
    r=7.5 if h in (2,4,6) else 8.3
    placed=[]
    for i,l,pos,amt in sorted(centers,key=lambda v:-v[-1]):
        target=pos.copy()
        if h==6 and i in [11,9,15]:
            target+=np.array({11:(17,0),9:(23,-5),15:(6,18)}[i])
            stroke(*pos,*target,.9);circ(*pos,1.15,ink)
        elif any(np.linalg.norm(pos-v)<2*r+2 for v in placed):
            trials=[pos+np.array([cos(a),sin(a)])*r0 for r0 in [18,25,34] for a in np.arange(0,2*pi,.5)]
            target=next(v for v in trials if all(np.linalg.norm(v-q)>=2*r+2 for q in placed))
            stroke(*pos,*target,.9)
            circ(*pos,1.35,ink)
        assert all(np.linalg.norm(v-target)>r*2+1 for v in placed),(h,i,target)
        placed.append(target)
        badge(*target,l,r)
def proof():
    global c
    c=canvas.Canvas(str(tmp/'draft.pdf'),pagesize=A4)
    for h in holes:
        c.setLineJoin(1)
        view(h,(43,108,BW-16,384 if h==6 else 347),'exploded',True)
        view(h,(65,545,BW-60,225))
        c.showPage()
    c.save()
    render(tmp/'draft.pdf','d',1.24)
def render(path,prefix,zoom=1.25):
    import pypdfium2 as pf
    doc=pf.PdfDocument(path)
    for i,p in enumerate(doc):
        p.render(scale=zoom).to_pil().save(tmp/(prefix+str(i+1)+'.png'))
    doc.close()
if args.proof:proof()

def desc(h,l,p):
    if l=='D' and h in [1,5]:return 'Sloping pair'
    if l=='C' and h==5:return 'Pointed top'
    s=[]
    if h==1 and l=='A':s.append('4 corners')
    for d,n in Counter(k['d'] for k in p['cutouts'] if k['shape']=='round').items():
        s.append(f'{n} × Ø{d}')
    n=sum(k['shape']=='square' for k in p['cutouts'])
    if n:s.insert(0,str(n)+(' notch' if h==3 else ' slot' if n==1 else ' slots'))
    return ', '.join(s) or 'Plain'
def cut_table(h):
    start=86
    row={1:21,2:18,3:24,4:19,5:21,6:16.7,7:23,8:26}[h]
    fs=10.4 if h==6 else 11.2
    xs=[M+20,M+48,M+231,M+290,M+397]
    rect(M,start,BW,21,light)
    for j,name in enumerate(['Letter','Piece','How many','Size (mm)','Shape']):
        txt(xs[j],start+14.2,name,9.7,'b',align='c' if j in (0,2) else 'l')
    y=start+21
    audit[h]['table']=[]
    for l,p in sorted(parts[h].items()):
        n=counts[h][l];audit[h]['table']+=[l]*n
        yy=y+row/2
        badge(xs[0],yy,l,min(7.45,row/2-1.75),9.3 if h==6 else 10)
        for j,t in enumerate([p['piece'],n,dim(p['cut_size']),desc(h,l,p)],1):
            txt(xs[j],yy+fs*.33,t,fs,'b' if j==2 else 'r',align='c' if j==2 else 'l',limit=[0,154,42,101,126][j])
        y+=row
        stroke(M,y,R,y,.48,linegrey)
    return y
def dblank(h):
    return next((a,b) for page in sheets[h][2] for _,_,a,b,l,n in page if n==2)
def flat(h,l,x,y,w,t,mode='normal',labels=False,mark=False):
    p=parts[h][l]
    loops=rings(p)
    if mode=='back':loops=[[(v,u) for u,v in ring] for ring in loops]
    if mode=='pair':
        a,b=dblank(h)
        loops=[parts[h][l]['outline'],[(u,b-v) for u,v in next(q for q in holes[h] if q['letter']==l)['outline']]]
    else:a,b=np.max(loops[0],axis=0)
    sc=min(w/a,t/b)
    ox=x+(w-sc*a)/2
    oy=y+(t+sc*b)/2
    mp=lambda q:np.array([ox+sc*q[0],oy-sc*q[1]])
    if mark:
        rect(ox,oy-sc*b,sc*a,sc*b,None,.68,.48)
    pl=[[mp(i) for i in ring] for ring in loops]
    if mode=='pair':
        for ring in pl:poly(ring,.94,ink,.76)
        for u,v in [(.23,.75),(.77,.25)]:badge(*mp((u*a,v*b)),'D',6.7,8.5)
    else:
        poly(pl[0],.955,ink,.9,pl[1:])
    for i,k in enumerate(p['cutouts']):
        xx,yy=mp((k['u'],k['v']))
        if k['shape']=='round':
            if k['d']*sc>=7:
                s=min(3.1,k['d']*sc*.31)
                stroke(xx-s,yy,xx+s,yy,.52)
                stroke(xx,yy-s,xx,yy+s,.52)
            elif k['d']*sc<3.8:
                circ(xx,yy,k['d']*sc/2,white,ink,.94)
        if labels:
            dx=-(5+sc*(k.get('d',k.get('a',0))/2))
            if h==4 and l=='C' and not i:dx=-dx
            txt(xx+dx,yy+2.9,str(i+1),8.6,'n',align='c')
    return mp
def tile(x,y,letter,name,w):
    badge(x+8,y-4,letter,7.7,10)
    txt(x+21,y,name,10.9,'b',limit=w-19)
def flats(h,start,end):
    # Each position below is read from its own board, in local (u, v).
    y=start+25
    keys=[l for l,p in sorted(parts[h].items()) if p['cutouts'] or len(p['outline'])!=4 or (l=='D' and h in (1,5))]
    audit[h]['flat']={l:counts[h][l] for l in keys}
    caption={1:'Measure from the ramp end (left) and the top edge shown.',
        2:'60 × 370 slots. Measure across from the tee end (left) and down from the top.',
        3:'Tee on the left. Both notches meet at the joint.',
        4:'Centres from the tee end (left) / from the top edge shown.',
        5:'Measure from the low end (left) and the top edge shown.',
        6:'',7:'',8:''}[h]
    section(y,'Shaped cuts',caption)
    y+=24
    if h==1:
        tile(M,y,'A','Island top',230)
        f=flat(h,'A',M+24,y+14,164,end-y-73,mark=True)
        x,y0=f((0,1200));x1,_=f((300,1200))
        stroke(x,y0-4,x1,y0-4,.5)
        for x2 in (x,x1):stroke(x2,y0-6,x2,y0,.5)
        txt((x+x1)/2,y0-7,'300',9,'s',align='c')
        txt(M,end-40,'Mark 300 on both edges at each corner.',10.25)
        txt(M,end-23,'Ø111 centre  950 across, 600 down.',10.25,'s')
        x=M+266
        tile(x,y,'D','Ramp sides',240)
        a,b=dblank(h)
        flat(h,'D',x+3,y+32,245,120,'pair')
        txt(x,y+177,'Cut both from '+dim([a,b])+'.',11,'s')
        txt(x,y+195,'One sloping cut makes the pair.',10.5)
        txt(x,y+213,'Low end 112. High end 200.',10.5)
    if h==2:
        w=(BW-36)/4
        for j,l in enumerate(keys):
            x=M+j*(w+12)
            p=parts[h][l]
            tile(x,y,l,'Box '+str(j+1),w)
            flat(h,l,x,y+11,w,106,labels=(l=='C'))
            for i,k in enumerate(p['cutouts']):
                yy=y+132+28*i
                if k['shape']=='square':
                    u,v=k['u'],k['v'];a=k['a']/2;b=k['b']/2
                    z=p['cut_size'][1]-v
                    txt(x,yy,('' if l!='C' else str(i+1)+'   ')+f'{measure(u-a)} to {measure(u+a)} across',9.55,'s',limit=w+2)
                    txt(x,yy+13,('' if l!='C' else '     ')+f'{measure(z-b)} to {measure(z+b)} down',9.55,'r')
                else:
                    txt(x,yy,'Ø111 centre',10,'s')
                    txt(x,yy+14,'738 across, 600 down',9.7)

    if h==3:
        for i,l in enumerate(keys):
            x=M+i*270
            tile(x,y,l,'Box '+str(i+1),230)
            mp=flat(h,l,x,y+36,254 if i==0 else 254*1580/1720,112)
            txt(x,y+177,'230 × 270 notch at the '+('far end.' if i==0 else 'near end.'),11,'s')
            txt(x,y+194,'Leave 165 on each side.',11)
            if i==1:
                txt(x,y+218,'Ø111 centre  1400 from the notched end,',10.8,'s')
                txt(x,y+233,'470 down from the top edge shown.',10.8)
            else:
                txt(x,y+218,'Keep both cutouts.',10.8,'b')
    if h==4:
        w=(BW-32)/3
        for j,l in enumerate(keys):
            x=M+j*(w+16)
            p=parts[h][l]
            tile(x,y,l,'Box '+str(j+1),w)
            flat(h,l,x,y+11,w,w/2,labels=True)
            for i,k in enumerate(p['cutouts']):
                yy=y+111+i*14
                txt(x,yy,i+1,9.6,'n')
                txt(x+16,yy,'Ø'+str(k['d']),10,'s')
                txt(x+56,yy,f"{k['u']} / {600-k['v']}",10.5)
        note(end-35,'Measure the Ø21 holes from the edges shown. They clear F and G by about 110.',25)
    if h==5:
        ww=(BW-34)/3
        for i,(l,t) in enumerate([('A','Ramp'),('C','Back board'),('D','Ramp sides')]):
            x=M+i*(ww+17)
            tile(x,y,l,t,ww)
            f=flat(h,l,x,y+15,ww,130,['normal','back','pair'][i],i==0,mark=i==1)
            if i==0:
                txt(x,y+166,'All six holes are Ø111.',10.4,'b')
                txt(x,y+182,'Centre from low end / top',10,'s')
                for j,k in enumerate(parts[h][l]['cutouts']):
                    xx=x+(j//3)*(ww/2+2)
                    yy=y+201+(j%3)*15
                    txt(xx,yy,j+1,9.6,'n')
                    txt(xx+13,yy,f"{k['u']} / {800-k['v']}",9.8)
            elif i==1:
                txt(x,y+166,'800 wide. Sides 800 high.',10.5,'s')
                para(x,y+183,'Mark the middle at 980. Cut to the top of each side.',ww,10.4)
            else:
                txt(x,y+166,'Cut both from '+dim(dblank(h))+'.',10.3,'s')
                para(x,y+183,'Make one sloping cut. Low end 112. High end 372.',ww,10.4)
    if h==6:
        for i,(l,t) in enumerate([('B','Second low deck'),('H','Tunnel front')]):
            x=M+i*266
            tile(x,y,l,t,238)
            flat(h,l,x,y+11,107,59)
            if i==0:lines=['Ø111 centre','700 from corner end,','300 from either side.']
            else:lines=['3 holes, each Ø111','120, 300, 480 across,','295 up from bottom.']
            for j,s in enumerate(lines):txt(x+118,y+25+14*j,s,10.15,'s' if j==0 else 'r')
    if h in (7,8):
        l=keys[0]
        tile(M,y,l,parts[h][l]['piece'],240)
        k=parts[h][l]['cutouts'][0]
        mp=flat(h,l,M,y+23,294,end-y-48)
        x=M+318
        txt(x,y+68,'Ø111 centre',12.4,'b')
        txt(x,y+91,str(k['u'])+' from the '+('bridge' if h==7 else 'tee')+' end.',11.5)
        txt(x,y+110,'400 from either side.',11.5)
        if h==8:txt(x,y+144,'The hole is near the far end.',11,'s')

def sheetplan(h,sy):
    sw,sh,layouts=sheets[h]
    section(sy,'Sheet layouts',dim([sw,sh])+' each     •     Grey is left over')
    audit[h]['sheet']=[]
    vertical=len(layouts)==3
    if vertical:
        w=min((BW-24)/3,(782-sy-29)/2)
        gap=(BW-3*w)/2
    else:w=(BW-16)/2;gap=16
    for i,layout in enumerate(layouts):
        x=M+(i if vertical else i%2)*(w+gap)
        y=sy+30+(0 if vertical else (i//2)*(w*.5+22))
        sc=w/(sh if vertical else sw)
        shgt=sc*(sw if vertical else sh)
        txt(x,y-5,'Sheet '+str(i+1),9.6,'b')
        rect(x,y,w,shgt,.83,ink,.65)
        points=[]
        for xx,yy,a,b,l,n in layout:
            audit[h]['sheet']+=[l]*n
            if vertical:xx,yy,a,b=sh-yy-b,xx,b,a
            X,Y=x+xx*sc,y+yy*sc
            ww,tt=a*sc,b*sc
            rect(X,Y,ww,tt,white,ink,.57)
            if n==2:
                # Pair in one blank. Both faces use the actual mirrored cut outlines.
                for j,q in enumerate([q for q in holes[h] if q['letter']==l]):
                    poly([(X+u*sc,Y+(v if j==0 else b-v)*sc) for u,v in q['outline']],white,ink,.5)
                points.extend([(X+ww*.22,Y+tt*.28,l),(X+ww*.78,Y+tt*.72,l)])
            else:
                mid=np.array([X+ww/2,Y+tt/2])
                along=np.array([1,0] if ww>tt else [0,1])
                for z in (0,.21,-.21,.32,-.32):
                    px,py=mid+along*z*max(ww,tt)
                    if all(math.hypot(px-x0,py-y0)>12 for x0,y0,_ in points):break
                points.append((px,py,l))
        for xx,yy,l in points:
            badge(xx,yy,l,5.35,7.75)
def cut(h,n):
    ps=holes[h]
    head(h,'Cut',f'{len(ps)} pieces     /     {len(sheets[h][2])} sheets     /     12 mm plywood',n)
    y=cut_table(h)
    end={1:618,2:472,3:618,4:504,5:618,6:513,7:618,8:618}[h]
    flats(h,y,end)
    stroke(M,end-9,R,end-9,.65,linegrey)
    sheetplan(h,end+8)
    c.showPage()

def cover():
    begin('Frame guide',1)
    txt(M,58,'Mini golf',30,'b')
    txt(R,45,'8 frames    /    '+str(sum(map(len,holes.values())))+' pieces    /    '+str(sum(len(s[2]) for s in sheets.values()))+' sheets',13.6,'b',align='r')
    txt(R,63,'12 mm plywood throughout',11,'s',grey,'r')
    stroke(M,81,R,81,1.9)
    for h,ps in holes.items():
        x=M+((h-1)%2)*(BW/2+10)
        y=81+((h-1)//2)*178.5
        ww=BW/2-10
        if h%2==1 and h>1:stroke(M,y,R,y,.7,linegrey)
        txt(x,y+25,f'Hole {h}',15,'b')
        txt(x+ww,y+24,f'{len(ps)} pieces    /    {len(sheets[h][2])} sheets',10.8,'s',grey,'r')
        view(h,(x+5,y+36,ww-10,129),record='overview')
    stroke(W/2,95,W/2,779,.5,linegrey)
    c.showPage()
def standard():
    begin('Standard box',2)
    txt(M,58,'One standard box',26,'b')
    txt(R,54,'Holes 2, 3, 4, 6, 7 and 8',12,'s',grey,'r')
    stroke(M,74,R,74,1.8)
    txt(M,97,'This is the first box of hole 8. Use the sizes and positions on each hole’s pages.',11.4)
    ps=holes[8]
    steps=[('Stand the cross pieces','Stand the 88 mm pieces at both ends and the middle. Fix the 200 mm sides with two screws at each contact.'),
           ('Lower the deck','Rest the deck on the cross pieces. Screw down about every 200.'),
           ('Fix both sides','Screw through the sides into the deck edge about every 300. Keep the decks level at the joint.'),
           ('Close the outer end','Fit an end board at the tee and at the far end only. Leave the joints open.')]
    for i,(title,body) in enumerate(steps):
        w=BW/2-12
        x=M+(i%2)*(w+24)
        y=121+(i//2)*267
        txt(x,y+20,i+1,24,'n')
        txt(x+27,y+18,title,14.3,'b')
        pieces=[ps[1:6],ps[:6],ps[:6],ps[:6]+[ps[12]]][i]
        screen,sc=view(8,(x+7,y+31,w-14,143),'drop' if i==1 else 'fixed',ps=pieces)
        if i==2:
            for j in [1,2]:
                p=ps[j];v=point(p,p['cut_size'][0]/2,ps[0]['origin'][2]+T/2,T)
                a=screen(v+np.array(p['N'])*275);b=screen(v)
                arrow(a,b)
        para(x,y+192,body,w,11,'r',14.3)
    stroke(M,372,R,372,.75,linegrey)
    stroke(W/2,125,W/2,620,.6,linegrey)
    stroke(M,640,R,640,1)
    section(665,'Before you screw')
    para(M,687,'Use 3.5 × 40 or 4 × 40 screws and wood glue. Drill 2.5 pilot holes. Aim at the middle of the 12 mm edge.',BW,11.2,'r',15)
    para(M,726,'Sink the screw heads flush. Leave the boxes separate for transport.',BW,11.2)
    note(747,'Do not stand on the frames. Check first if any boards were cut from an older list.',32)
    c.showPage()
def arrow(a,b):
    v=(b-a)/np.linalg.norm(b-a)
    r=np.array([v[1],-v[0]])
    stroke(*a,*b,3,white)
    stroke(*a,*b,1.6,ink)
    poly([b,b-7*v+3*r,b-7*v-3*r],ink,None)
instructions={
1:['Fix both E and end H on top of B. Screw from below every 150. Sink the heads.',
   'Between the two D sides, set K at 370 and J at 736 from the low end.',
   'Dry-fit C on K and J. Check both supports touch C. Fix C with its low edge on the floor.',
   'Put three G between the two F, at the ends and centre. Centre A with 170 overhang.'],
2:['Make four boxes. Put three G under each deck and one F on each side.',
   'Start at the tee. Fit decks A, B, C and D in order. Keep the same end facing the tee.',
   'Fit one E at the start of A and one E at the far end of D.'],
3:['Box 1 uses A and two C. Set F at 0, 757, 1514 and 1684 from the tee end.',
   'Box 2 uses B and two D. Set F at 24, 194, 884 and 1568 from the notched end.',
   'Measure to the near face of each F. Face the notches together. Keep both cutouts.',
   'Fix an E across each outer end. Leave the joint open.'],
4:['Cut all holes in A, B and C first. They clear F and G.',
   'Fix G from below each deck. Set its aisle face 90 from the wall on each side.',
   'Make three boxes in order A, B, C. Use three H and two D per box.',
   'Lay F on each G against D. Screw down and through D. Fit E at both outer ends.'],
5:['Fix both F and end J on B. Screw from below every 150. Sink the heads.',
   'Between sides D, stand H at 537 and E at 1208 from the low end.',
   'Dry-fit A on H and E. Check both supports touch A. Fix A with its low edge on the floor.',
   'Fit G level behind A. Its top is 192 above the floor.',
   'Stand C between the sides at the far end. Screw through both D sides.'],
6:['Fit the high deck A on three K. Add both E and end J. The deck top is 240 high.',
   'Fit H between both F. Put L 12 behind H and Q 4 in from the low end. Dry-fit D. Check it rests on both before fixing. Leave lid C loose.',
   'Put R across the first low corner at 45°. Mark 300 along both edges of A. Fix from below.',
   'Set low decks A and B on three Q each. Fit G along both outer edges and inside B.',
   'Fit P inside A. Leave 612 open for the ramp. Fit N at the corner and M at the end.'],
7:['Set B on two H with 700 along the lane. Fit two G and one end F.',
   'Set four H between sides D. Measure 0, 594, 1194 and 1788 from the start of C to each near face.',
   'Centre C on the four H. Use two screws per H. Check both diagonals match.',
   'Under A, set H at 0, 394 and 1088 from the bridge end. Fit both E and the last F.'],
8:['Make two boxes. Use three E under each deck and one C on each side.',
   'Put A at the tee. Turn B so its hole is near the far end.',
   'Fit one D at the start of A and one D at the far end of B.']}
def build(h,n):
    label=['','Lane, ramp and island','Four boxes','Two long boxes','Three boxes with benches','Lane and ramp','High box, tunnel and two low boxes','Two boxes and a bridge','Two boxes'][h]
    head(h,'Build',label,n)
    section(98,'Fit the pieces',f'{len(holes[h])} pieces     /     Tee at the left')
    height=384 if h==6 else 347
    view(h,(43,108,BW-16,height),'exploded',True,record='exploded')
    y=108+height+14
    stroke(M,y,R,y,1)
    size=10.7 if h==6 else 11.1
    line=13.5 if h==6 else 14.4
    y+=10
    for j,s in enumerate(instructions[h]):
        txt(M+1,y+15,j+1,19.5,'n')
        y=max(y+27,para(M+30,y+12,s,BW-30,size,'r',line)+2.7)
    y+=15
    section(y,'Finished',f"Leave {['','three parts','four boxes','two boxes','three boxes','both parts','four parts','three parts','both boxes'][h]} separate.")
    view(h,(M+15,y+8,BW-30,783-y),'finished',record='finished')
    c.showPage()
def manual(team=False):
    global c,audit
    audit=defaultdict(dict)
    file=out/('Mini-Golf-Team.pdf' if team else 'Mini-Golf-Carpenter.pdf')
    c=canvas.Canvas(str(file),pagesize=A4,pageCompression=1)
    c.setTitle('Mini golf  |  '+('Team' if team else 'Carpenter'))
    c.setAuthor('')
    if not team:c._doc.Catalog.setPageLayout('TwoColumnLeft')
    cover()
    standard()
    n=3
    for h in holes:
        if team:
            team_page(h,n)
            n+=1
        cut(h,n);build(h,n+1)
        n+=2
    c.save()
    if args.render:render(file,'t' if team else 'p')
    return file

# Team diagrams. Only the frame is a fabrication drawing. The symbols for
# equipment illustrate the supplied team PDF. They never enter the board list.
grass='#94CA82'
red='#DA5143'
blue='#418FC6'
gold='#FFCC4D'
navy='#254776'
def tint_for(h,p):
    l=p['letter']
    if h in (1,2,6,7,8) and l in {1:'ABC',2:'ABCD',6:'ABD',7:'ABC',8:'AB'}[h]:return grass
    if h==3 and l in 'AB':return '#A5ABB6'
    if h==4 and l=='F':return '#4275B2'
    if h==4 and l in 'ABCDE':return '#CBD3DE'
    if h==5:
        if l in 'CDFJ':return '#D94E42'
        if l=='G':return '#6094BD'
        if l in 'AB':return '#FFF6E7'
    if h==6 and l=='C':return navy
    if h==8 and l in 'CD':return navy
    return None
def extras(h):
    ans=[]
    if h==1:
        # Offset the octagon by 20 cm on the floor using the edge normals.
        p=parts[1]['A']
        P=transform(p,p['outline'],0,[0,0,-p['origin'][2]])
        line=P[:,:2]-np.roll(P[:,:2],1,axis=0)
        norm=np.c_[line[:,1],-line[:,0]]/np.linalg.norm(line,axis=1)[:,None]
        new=[v+np.r_[np.linalg.solve([norm[i],norm[(i+1)%len(P)]],[200,200]),0] for i,v in enumerate(P)]
        ans.append(Face(-1,new,'#7FC2E8',[P]))
    if h==8:
        # The profile is traced as fractions of the source skyline graphic.
        top=np.array([(0,0),(0,.43),(.10,.43),(.10,.72),(.21,.72),(.21,.33),(.32,.33),(.32,.86),(.4,1),(.47,.76),(.47,.32),(.61,.32),(.61,.60),(.73,.60),(.73,.12),(.86,.12),(.86,.41),(1,.41),(1,0)])
        ans.append(Face(-1,[[holes[h][-1]['origin'][0],410-820*a,200+300*b] for a,b in top],'#213653'))
    return ans
def decor(h,s,sc):
    def ground(x,y,z=100):return s([x,y,z])
    def oval(x,y,z,r,fill,edge=ink,lw=.7):
        poly([ground(x+r*cos(t),y+r*sin(t),z) for t in np.linspace(0,2*pi,48)],fill,edge,lw)
    def cyl(x,y,z,r,t,shade):
        ang=np.linspace(pi-az,2*pi-az,25)
        def edge(zz):return [ground(x+r*cos(a),y+r*sin(a),zz) for a in ang]
        poly(edge(z)+edge(z+t)[::-1],shade,ink,.86)
        oval(x,y,z+t,r,shade,ink,.8)
    def loop(u,v,z,axis,r,a0,a1,width,col):
        coords=[s(np.array([u,v,z])+axis*(r*cos(a))+[0,0,r*sin(a)]) for a in np.linspace(a0,a1,100)]
        trail(coords,width+1.3,ink)
        trail(coords,width,col)
    def panel(a,b,z,high,fill):
        poly([ground(*a,z),ground(*b,z),ground(*b,z+high),ground(*a,z+high)],fill,ink,.8)
    def redraw(p):
        for f in solid(p,np.zeros(3),tint_for(h,p)):
            poly(f.xy*sc+ground(0,0,0),f.fill,f.edge,.79*f.lw)
    def score(k,p,i):
        xx,yy=s(point(p,k['u'],k['v'],T))
        txt(xx-13,yy+2.5,str(i),8.3,'n','#A82426','c')
    if h==1:
        p=parts[h]['A']
        x,y,z=point(p,*np.mean(p['outline'],axis=0),T)
        cyl(x,y,z,80,100,'#DDD7C6')
        # A schematic statue symbol, scaled to the stated height.
        cx,cy=ground(x,y,z+100)
        unit=600*sc*cos(el)
        def icon(P,fill):
            poly([(cx+a*unit,cy-b*unit) for a,b in P],fill,ink,.72)
        icon([(-.13,0),(.13,0),(.13,.13),(-.13,.13)],'#5C9C91')
        icon([(-.105,.13),(.10,.13),(.065,.57),(.09,.64),(.04,.69),(-.05,.69),(-.09,.58)],'#58AA99')
        icon([(-.05,.68),(-.055,.81),(.05,.81),(.05,.68)],'#66B5A3')
        icon([(-.065,.79),(-.12,.86),(-.04,.83),(0,.9),(.04,.83),(.12,.86),(.06,.79)],'#58AA99')
        icon([(.045,.58),(.092,.63),(.11,.91),(.155,.91),(.155,.55),(.10,.49)],'#6FBBA6')
        icon([(.098,.905),(.16,.905),(.155,.95),(.135,1),(.11,.96)],gold)
    if h==2:
        for p in holes[h]:
            for k in p['cutouts']:
                if k['shape']!='square':continue
                poly([s(point(p,u,v,T)) for u,v in uvcut(k)],grass,grass,1.2)
                x,y,z=point(p,k['u'],k['v'],T)
                # The wheel symbol spans the slot. No selected tyre diameter.
                a=k['b']/2
                u=np.array([0,1,0]);center=ground(x,y,z+a/2)
                for alpha in np.linspace(-pi/6,7*pi/6,9):
                    stroke(*center,*ground(x,y+a*cos(alpha),z+a/2+a*sin(alpha)),.82)
                loop(x,y,z+a/2,u,a,-pi/6,7*pi/6,3.9,'#3F4247')
                circ(*center,2.1,.25)
        for p in holes[h]:
            if p['letter']=='F' and p['N'][1]<0:redraw(p)
    if h==3:
        x=holes[3][7]['origin'][0]
        p=parts[h]['A'];k=p['cutouts'][0]
        poly([ground(x+a*k['a'],b*k['b']/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],red,ink,.82)
        loop(x,0,310,np.array([1,0,0]),210,-pi*.45,pi*1.45,8.5,red)
        for sign in (-1,1):
            panel((1050,sign*300),(1500,sign*k['b']/2),100,100,'#E7C37A')
        for x,sign in [(2450,-1),(2950,1)]:
            taxi=[(0,0),(0,.47),(.19,.47),(.32,1),(.72,1),(.81,.48),(1,.48),(1,0)]
            for dx in [T,-T]:
                poly([ground(x+dx,sign*300*(1-a),100+100*b) for a,b in taxi],gold,ink,.75)
        for p in holes[h]:
            if p['letter'] in 'CD' and p['N'][1]<0:redraw(p)
    if h==4:
        # The seven example foot positions below are artwork pixels in the
        # 1500 x 845 illustration on PDF p. 12, mapped to its deck plane.
        pp=[(341,566,red),(387,609,'#F5953D'),(511,559,blue),(599,500,'#9164BB'),(732,505,'#976EBE'),(812,412,'#EF9541'),(927,328,'#50986E')]
        elements=[]
        for p in holes[h]:
            for k in p['cutouts']:
                if k['d']==21:
                    x,y,z=point(p,k['u'],k['v'],T)
                    elements.append((x,y,None,0))
        for j,(x0,y0,col) in enumerate(pp):
            x,y=np.linalg.solve([[.355,-.224],[-.1435,-.225]],[x0-106,y0-705])
            elements.append((x,y,col,0.62 if j in (0,4) else 1))
        for x,y,col,rel in sorted(elements,key=lambda v:-(v[0]*sin(az)+v[1]*cos(az))):
            if not col:cyl(x,y,100,10,350-100,'#505561');continue
            cx,cy=ground(x,y)
            # Passenger symbols inherit their graphic proportions from the PDF.
            f=sc*100/.32*cos(el)
            bw=f*.15
            t=f*rel
            rect(cx-bw,cy-t*.78,bw*2,t*.78,col,ink,.76)
            circ(cx,cy-t*.82,bw*.85,'#F0C7A5',ink,.74)
        for p in holes[h]:
            if p['letter']=='D' and p['N'][1]<0:redraw(p)
    if h==5:
        p=parts[h]['A']
        for j,k in enumerate(p['cutouts']):score(k,p,j+1)
    if h==7:
        # Tower symbols follow the same deck endpoints as bridge C.
        p=parts[h]['C']
        for u in [0,p['cut_size'][0]]:
            x,y,z=point(p,u,100,T)
            shape=[(-180,0),(-180,460),(180,460),(180,0),(100,0),(100,200),(-100,200),(-100,0)]
            poly([ground(x,a,z+b) for a,b in shape],'#D6C6A5',ink,.8)
            for side in (-1,1):
                poly([ground(x,a+side*50,z+b) for a,b in [(-30,200),(-30,310),(0,365),(30,310),(30,200)]],white,ink,.55)
    if h==8:
        # Example locations read in the pixel coordinates of p. 24, never
        # specified as drilled positions. Use the PDF's equipment sizes.
        def sample(x,y):
            return np.linalg.solve([[.480,-.299],[-.159,-.252]],[x-166,y-655])
        for px,py,side in [(190,505,1),(668,611,-1),(791,306,1),(1268,409,-1)]:
            x,_=sample(px,py)
            tri=[(x-100,side*400),(x+100,side*400),(x,side*300)]
            for a,b in zip(tri,tri[1:]+tri[:1]):panel(a,b,100,80,'#E5AC27')
            poly([ground(a,b,180) for a,b in tri],gold,ink,.74)
        x=parts[h]['B']['origin'][0]
        pro=[(x+600*(t-.5),100+50*sin(pi*t)**2) for t in np.linspace(0,1,35)]
        poly([ground(u,-120,z) for u,z in pro],'#6199CD',ink,.7)
        poly([ground(u,120,z) for u,z in pro]+[ground(u,-120,z) for u,z in pro[::-1]],'#AFD8F6',ink,.82)
        for px,py,col in [(332,546,red),(438,478,blue),(480,622,'#F39838'),(582,560,'#9F68BD'),(903,368,red),(1004,307,blue),(1047,450,'#F39838'),(1153,382,'#9F68BD')]:
            u,v=sample(px,py)
            cyl(u,v,100,55,158,col)
        for p in holes[h]:
            if p['letter']=='C' and p['N'][1]<0:redraw(p)

# Copy edited from the individual "what we add" pages. Team units are cm.
team_rows={
1:[('3D printed statue','60 tall','Use a 10 cm length of Ø16 pipe in the island centre. Screw into the cross piece below.'),
   ('Grass','Lane 60 × 150\nRamp 60 × 76\nIsland 120 × 120','Run one strip over the joint between the lane and ramp.'),
   ('Blue felt and lawn edging','Ring 20 wide','Lay it on the floor round the island. Water adds one stroke.'),
   ('Cup','Ø11 pipe, 10 long\n3.6 of foam','Stand it on the floor in the hole. Put the foam in the bottom. Use this cup on every hole with a cup.'),
   ('4 flat steel plates','About 10 long','Fix outside the sides at the lane joint. At the island, bend the plates to the slope and fit under the grass.')],
2:[('4 bike wheels','38 to 42 across\nTyre up to 5.5 wide','Drop them through the slots to the floor. Pack foam strips into each slot to hold the wheel upright.'),
   ('3 printed fillers','Existing design','Fit between wheel and rail on wheels 1, 3 and 4. Measure the real wheels before printing.'),
   ('Grass','120 × 480','Cover the slots. Cut a slit for each wheel.'),
   ('Cup and 6 flat steel plates','See hole 1 for cup','Fix one plate outside each side of every joint.')],
3:[('3D printed loop','42 across','Drop both base halves into the notch. Screw into the cross pieces 3 and 20 from the joint.'),
   ('2 taxis','4 boards, 30 × 10','Glue in pairs. From the tee, put the first at 245 by the right rail and the second at 295 by the left rail.'),
   ('2 funnel boards','60 × 10 each','Trim to fit from the rails at 105 to the mouth of the loop at 150.'),
   ('Road paint and felt','','Fit foam at the end.'),
   ('Cup and 2 flat steel plates','See hole 1 for cup','')],
4:[('6 poles','Ø2 tube, 35 long','The poles go through the holes to the floor.'),
   ('6 wood blocks','About 9 × 9 × 7\nØ2.1 hole','Cut from a fence post. Screw one under the deck at each pole. The 1.2 cm plywood alone will not hold a pole if it gets knocked.'),
   ('7 printed passengers','','Choose their places in the play test. Then screw them down.'),
   ('Floor and wall vinyl, seat covers','','Leave the seat covers off if time is short.'),
   ('Cup and 4 flat steel plates','See hole 1 for cup','')],
5:[('6 plastic tubs','About 12 across\nUp to 7 deep','Use tubs that narrow at the bottom. Tape or staple one under each ball hole. These replace 30 small box pieces.'),
   ('Scores 1 to 6, paint and lettering','','The top hole scores 1. Mark 2 to 6 as shown above.'),
   ('Varnish','','Sand the hole edges and the joint at the foot of the ramp. Varnish the lane and ramp.'),
   ('Felt and 2 steel plates','','Fit the felt in the ball tray.')],
6:[('Grass','60 × 120\n60 × 70\n60 × 240','Cover the ramp too. Run the grass over its low edge so there is no step up.'),
   ('Lid sign','70 × 62','Keep the lid removable so you can fetch a stuck ball.'),
   ('Cup, 5 flat steel plates and 1 angle bracket','See hole 1 for cup','Fit the bracket in the inside corner where the green meets the covered ramp.'),
   ('Optional loose boards','1 or 2 boards\n36 × 10 each','If all three tunnels play the same, stand one board on the green. Move it until they play differently.')],
7:[('Grass on the bridge','20 × 180','Cover the bridge as well as the decks. Otherwise the ball meets a step at the goal end.'),
   ('2 printed towers','36 wide, 46 tall','Stand one on each deck at the ends of the bridge.'),
   ('Cords and LED strings','',''),
   ('Grass on the decks','80 × 70\n80 × 110',''),
   ('Cup and 4 flat steel plates','See hole 1 for cup','')],
8:[('8 bumpers','Ø11 pipe, 15.8 long','Try loose posts on the deck first. Find their places in the play test.'),
   ('Centre ramp','60 × 24, 5 high','Keep it loose so it lifts off.'),
   ('4 yellow wedges','20 × 10 × 8',''),
   ('Skyline sign','82 wide, at least 30 tall','Foam board is enough. Nothing hits it.'),
   ('Grass, cup and 2 flat steel plates','Grass 80 × 240','Use the same cup as on hole 1.')]}
changes={
1:['Three plain supports replace the long island ribs, thin skirt and triangular ramp ribs.',
   'The island top overhangs the frame by 17. Keep people off it. Use felt to close the gap if needed.'],
2:['Each side runs from the floor to the rail top in one piece. The ribs, end caps and joining plates are gone.',
   'Each box is now 120 × 120. It was 122 × 121.8. The lane is 5 shorter. The wheels keep their places in each box.',
   'The slots are already cut to 37 × 6. Buy wheels that fit them.'],
3:['The notch fits the printed base. Keep both cutouts. Put them back if the loop fails its test.',
   'The four cleats are gone. The cross pieces sit where the loop screws go.'],
4:['One long bench on each side replaces 30 seat pieces and 12 door boards. The aisle stays 42 wide.',
   'The doors are pictures above the benches. Leave a 25 cm gap in the seat covers at each door. The centres are 30, 120, 240 and 330 from the tee.'],
5:['The ramp is one board, 1.2 cm thick. The thin skin, curved pieces and cup boxes are gone.',
   'The ramp starts with a 12° fold. A firm putt may make the ball hop. Test it.',
   'One straight cut slopes the rails. They stand about 7.5 above the top of the ramp and 10 above the bottom.'],
6:['The ball goes through one of three mouths, down a covered ramp and onto the green. The crossing pipes are gone. This hole needs a new name.',
   'Test all three paths. The left ball may turn off the angled board towards the cup. The middle one may clip its end. The right one may bounce off the back rail. These paths are predictions.'],
7:['The bridge rests on the same four cross pieces as the side boards. Its ribs and spacers are gone. All three wood surfaces are level.',
   'The four 22 cm front rails are gone. If too many balls roll off beside the bridge, screw on boards 30 × 10.'],
8:['Each box has three cross pieces instead of five.',
   'We fit the bumpers, ramp and wedges. The frame can be built before the play test. Only the cup hole is fixed, 20 from the far end.']}
def team_page(h,n):
    name=names[h]
    begin('Hole '+str(h)+'   /   What we add',n,'team')
    txt(M,58,'Hole '+str(h),26,'b')
    stroke(M+97,36,M+97,61,1.1)
    txt(M+113,58,name,22,'b',limit=BW-199)
    txt(R,55,'TEAM    /    cm',11.5,'b',navy,'r')
    stroke(M,74,R,74,1.8)
    view(h,(M+5,88,BW-10,242 if h in (4,8) else 267),'team',record='team')
    y=375
    if h==4:
        txt(M,346,'Passenger positions are provisional. Choose them in the play test.',10.4,'s',grey)
        note(355,'The four Ø2.1 holes near the benches clear them by about 11 cm.',25)
        y=402
    if h==8:
        txt(M,350,'Provisional layout. Test the bumper positions with loose posts.',10.8,'s',grey)
    section(y,'We fit these ourselves')
    y+=10
    old,new=map(int,re.search(r'What changed \((\d+) pieces to (\d+)\)',pdf.pages[3*h-1].extract_text()).groups())
    assert new==len(holes[h])
    columns=[M+8,M+148,M+270]
    widths=[130,110,BW-278]
    styles=['s','r','r']
    rows=team_rows[h]
    for fs in [11.5,11.25,11,10.75,10.5,10.25,10]:
        lh=fs*1.25
        heights=[max(len(wrap(cell,w,fs,style)) for cell,w,style in zip(row,widths,styles))*lh for row in rows]
        nlines=sum(len(wrap(text,BW-21,fs)) for text in changes[h])
        space=784-y-23-sum(heights)-nlines*lh-40-6*(len(changes[h])-1)
        if space>=9*len(rows):break
    gap=min(17,space/len(rows))
    assert gap>7,(h,gap)
    rect(M,y,BW,22,light)
    for x,l in zip(columns,['Item','Size (cm)','Where it goes']):txt(x,y+15,l,10.4,'b')
    y+=22
    for row,ht in zip(rows,heights):
        for cell,x,w,style in zip(row,columns,widths,styles):
            if cell:para(x,y+gap*.5+fs*.87,cell,w,fs,style,lh)
        y+=ht+gap
        stroke(M,y,R,y,.55,linegrey)
    y+=25
    section(y,'What changed',str(old)+' pieces before     /     '+str(new)+' now')
    y+=19
    for text in changes[h]:
        circ(M+4,y-3.3,1.75,ink,None)
        y=para(M+16,y,text,BW-21,fs,'r',lh)+6
    assert y-lh-6<786,(h,y)
    c.showPage()

def verify(file,team):
    doc=PdfReader(file)
    assert len(doc.pages)==(26 if team else 18)
    pages=[page.extract_text() for page in doc.pages]
    for page in doc.pages:
        assert abs(float(page.mediabox.width)-W)<.001 and abs(float(page.mediabox.height)-H)<.001
        assert len(page.images)==0  # vector paths only
    print(file.name,len(doc.pages),'A4 pages')
    for h in holes:
        first=(h*3 if team else h*2)
        cut_text,build_text=pages[first:first+2]
        if team:
            assert ' mm' not in pages[first-1] and 'TEAM    /    cm' in pages[first-1]
        wood=pages[:2]+[cut_text,build_text]
        assert not re.search(r'\b(statue|wheels?|loop|poles?|pipes?|bumpers?|signs?|grass|paint|3D|printed|printing)\b',' '.join(wood),re.I)
        rows=cut_text.split('Shape\n',1)[1].split('Shaped cuts')[0].strip().splitlines()
        table=Counter()
        assert len(rows)==5*len(parts[h])
        for i in range(0,len(rows),5):
            l,name,n,size,shape=map(str.strip,rows[i:i+5])
            assert parts[h][l]['piece']==name and dim(parts[h][l]['cut_size'])==size
            table[l]+=int(n)
        sheets_printed=Counter(re.findall(r'(?m)^ *([A-Z]) *$',cut_text.split('Sheet layouts')[1]))
        labels=Counter(re.findall(r'(?m)^ *([A-Z]) *$',build_text.split('Tee at the left')[1].split('\n1\n')[0]))
        assert table==counts[h]==sheets_printed==labels,(h,table,sheets_printed,labels)
        for key in ('table','sheet','exploded','finished','overview')+(('team',) if team else ()):
            assert Counter(audit[h][key])==table,(h,key)
        expected=Counter()
        for p in holes[h]:
            ring=np.asarray(p['outline'])
            if p['cutouts'] or len(ring)!=4 or any(np.count_nonzero(edge)!=1 for edge in (ring-np.roll(ring,1,axis=0))):
                expected[p['letter']]+=1
        assert audit[h]['flat']==dict(expected)
        assert len(re.findall(r'(?m)^Sheet \d+',cut_text))==len(sheets[h][2])
        assert len(instructions[h])<=5
        print('Hole',h,'Table',sum(table.values()),'sheet labels',sum(sheets_printed.values()),'exploded labels',sum(labels.values()),'finished',len(audit[h]['finished']),'flat profiles',dict(expected))
    return pages
# 23 Dec: its page texts still say decks 100 high and holes 111. Update them before running this again; the current manuals are
# MiniGolf-Carpenter-Copy.pdf and MiniGolf-Team-Copy.pdf, from make_skeleton_pack.py.
def make_both():
    carpenter=verify(manual(False),False)
    team=verify(manual(True),True)
    for index in range(18):
        j=index if index<2 else index+index//2
        assert carpenter[index].splitlines()[4:]==team[j].splitlines()[4:],(index,j)
    print('All shared pages match. Total:',sum(len(ps) for ps in holes.values()))
if __name__=='__main__' and not args.proof:make_both()
