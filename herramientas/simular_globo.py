"""Draws the globe without opening the game, to look for visual errors: the map with its countries, bent with the formulas of
gfx/FX (latitudes, roll, polar ice). One image per view, side by side.

    python herramientas/simular_globo.py salida.png 1330,2900,1650 1600,1300,1900 ...

Each view is: camera height, column and row looked at. The latitude formulas are read from the shader; the roll, the closing
and the ice are copied here (rolled in shot(), view()): if MdrGlobeRoll or MdrPoleIce change, change them here too. It does not
draw names, light, stars or the frames, nor what the game leaves out of its view. About 15 seconds a view."""
import glob
import os
import re
import sys
from math import *

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS=None
MOD=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')).replace('\\','/')+'/'
MD=os.path.abspath(MOD+'../Millennium-Dawn-2.0.3').replace('\\','/')+'/'
src=open(MOD+"gfx/FX/standardfuncsgfx.fxh",encoding='latin-1').read()
W,H=4864.,2560.;R0=W/6.28318
def sat(v):return min(max(v,0),1)
def sm(a,b,x):
    t=sat((x-a)/(b-a));return t*t*(3-2*t)
ROWS=[.41100,.40344,.30808,.30924,.25705,.25373,.22462,.22265,.18113,.32456]
def row(z):
    v=z/H;return -1.3247+sum(s*sat((v-i*.1)/.1) for i,s in enumerate(ROWS))
def bend(h):
    t=sat((h-1000)/800);return t**3*(t*(t*6-15)+10)
TILT=radians(3.9)
def lat0(lz,cz,h):
    v=row(max(lz,436));w=sat((436-lz)/486);v=v*(1-w)-1.5708*w
    return v+bend(h)*atan2(lz-cz,h-9.56+R0)
ZE=935.4
merc=lambda la:.5*log((1+sin(la))/(1-sin(la)))
def sheet(z,la,r):
    la=max(min(la,1.53),-1.53)
    return r*((1-r)*(z-ZE)/R0+r*merc(la))
def latc(lz,h):
    r=max(bend(h),.02);v=lat0(lz,lz,h)  # no angle term
    return asin(tanh(sheet(lz,v,r)))+r*bend(h)*atan2(h*tan(TILT),h-9.56+R0)

def hsh(v):
    x=np.sin(v@np.array([12.9898,78.233,37.719]))*43758.5453;return x-np.floor(x)
def N(v):
    i=np.floor(v);f=v-i;f=f*f*(3-2*f);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                w=(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2]);o=o+w*hsh(i+np.array([a,b,c]))
    return o
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def slope(p,d):
    d=np.array(d);return N(p),(N(p+d*1e-4)-N(p-d*1e-4))/2e-4
dsp=lambda c:np.clip(94/255*(np.maximum(c,1e-6)/.17)**.84,0,1)
n3=lambda a,k,z:np.stack([a[...,0]*k,a[...,1]*k,np.broadcast_to(z,a.shape[:-1])],-1)
def view(h,lz,box,w=560):
    r=max(bend(h),.02);RR=R0/r;lx=2400;C=np.array([lx,9.56-RR,lz]);cam=np.array([lx,h,lz-h*tan(TILT)]);f=720/tan(radians(22.3))
    x0,y0,x1,y1=box;hh=int(w*(y1-y0)/(x1-x0));X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y1,y0,hh))
    d=np.stack([X/f,-cos(TILT)+Y/f*sin(TILT),sin(TILT)+Y/f*cos(TILT)],-1);d/=np.linalg.norm(d,axis=-1)[...,None]
    o=(cam-C)/RR;al=d@o;lc=latc(lz,h);lo=lx/4864*6.28318
    def earth(v):
        p=v[...,1]*sin(lc)+v[...,2]*cos(lc);fr=v[...,1]*cos(lc)-v[...,2]*sin(lc)
        return np.stack([v[...,0]*cos(lo)+fr*sin(lo),p,fr*cos(lo)-v[...,0]*sin(lo)],-1)
    D=al*al-o@o+1;hit=(D>0)&(al<0);B=earth(o+d*(-al-np.sqrt(np.maximum(D,0)))[...,None])
    show=float(ss(.02,.2,bend(h)));z,la=(2560,1.466) if lz>1200 else (0,-1.3247);s=1 if lz>1200 else -1
    rim=asin(tanh(abs(sheet(z,la,r))));In=np.where(B[...,1]*s>0,np.arcsin(np.clip(abs(B[...,1]),0,1))-rim,-9)
    H=1+.029*show;T=earth((o+d*(-al-np.sqrt(np.maximum(al*al-o@o+H*H,0)))[...,None])/H)
    a=T[...,[0,2]];a=a/np.linalg.norm(a,axis=-1)[...,None]
    br=N(n3(a,23,3.))*.6+N(n3(a,71,9.))*.4;ov=np.arcsin(np.clip(abs(T[...,1]),0,1))-rim-.013*br*show
    up=np.clip(In/np.maximum(In-ov,1e-4),0,1)
    st=N(n3(a,131,up*1.3))*.6+N(n3(a,317,up*2.7))*.4
    ice=np.array([.17,.225,.3])*(.47+.53*up+.43*(st-.5)+.57*ss(.83,1,up))[...,None]
    s1,g1=slope(T[...,[1,2,0]]*29+5,(0,.57,.83));s2,g2=slope(T[...,[2,0,1]]*83+9,(.57,.83,0))
    tone=.71+.57*(N(T*11)*.47+s1*.29+s2*.15+N(T*211+13)*.09)+.047*np.clip(g1+.7*g2,-2,2)
    k=ss(-.0011,.0011,ov)[...,None];ice=ice*(1-k)+np.array([.32,.345,.395])*tone[...,None]*k
    sea=np.array([.012,.077,.17])*.6;land=np.array([.21,.215,.27]) if s<0 else sea
    c=np.where((In>=0)[...,None],sea*(1-show)+ice*show,land);c=np.where(hit[...,None],c,0)
    return (dsp(c)*255).astype('uint8')
def load_map():
    own={};files={}
    for d in(MD,MOD):
        for f in glob.glob(d+'history/states/*.txt'): files[os.path.basename(f)]=f
    byid={}
    for f in sorted(files.values(),key=lambda f:f.replace('\\','/').startswith(MOD)):
        t=re.sub(r'#.*','',open(f,encoding='utf-8-sig',errors='replace').read());i=re.search(r'\bid\s*=\s*(\d+)',t);o=re.search(r'\bowner\s*=\s*(\w+)',t);p=re.search(r'\bprovinces\s*=\s*\{([^}]*)\}',t)
        if i and p: byid[int(i[1])]=(o[1] if o else None,[int(x) for x in p[1].split()])
    col={m[1]:tuple(map(int,m[2].split()[:3])) for m in re.finditer(r'(\w{3})\s*=\s*\{\s*color\s*=\s*(?:rgb|RGB)?\s*\{([\d\s]+)\}',open(MD+'common/countries/colors.txt',encoding='utf-8-sig',errors='replace').read())}
    rgb=np.array(Image.open(MOD+'map/provinces.bmp'))[1::2,1::2].astype(np.uint32);key=rgb[...,0]<<16|rgb[...,1]<<8|rgb[...,2]
    lut=np.zeros(1<<24,np.uint16);sea=np.zeros(1<<17,bool)
    for l in open(MOD+'map/definition.csv',encoding='latin-1'):
        q=l.split(';')
        if len(q)>4 and q[0].isdigit(): lut[int(q[1])<<16|int(q[2])<<8|int(q[3])]=int(q[0]);sea[int(q[0])]=q[4]!='land'
    prov=lut[key];tags=['']+sorted({o for o,_ in byid.values() if o});oi=np.zeros(1<<17,np.uint16)
    for o,ps in byid.values():
        if o:
            for x in ps: oi[x]=tags.index(o)
    O=oi[prov];cm=np.array(Image.open(MOD+'map/terrain/colormap_rgb_cityemissivemask_a.dds').convert('RGB'))/255.
    pal=np.array([(90,90,90)]+[col.get(t,(120,120,120)) for t in tags[1:]])/255.
    out=cm*.45+pal[O]*.55*.8;s=sea[prov];out[s]=(.06,.2,.35)
    e=np.zeros(O.shape,bool);e[:,1:]|=O[:,1:]!=O[:,:-1];e[1:]|=O[1:]!=O[:-1];out[e]*=.35
    return (np.clip(out,0,1)*255).astype('uint8')[::-1]


def vec(name,a,ret=1):
    b=re.search(r'float2? %s\( float x, float z \)\s*\{(.*?)\n\t\}'%name,src,re.S)[1];o=[]
    for l in b.split('\n'):
        l=l.strip()
        if not l or l.startswith(('//','if')) or 'return float2( 0.0f' in l:continue
        l=re.sub(r'^float2? ','',l).rstrip(';').replace('saturate','sat').replace('MAP_SIZE_Y','H').replace('MAP_SIZE_X','W');l=re.sub(r'(\d\.\d+)f',r'\1',l);o.append('  '+l)
    def ss(a,b,x):
        t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
    d=dict(sat=lambda v:np.clip(v,0,1),W=W,H=H,cos=np.cos,sin=np.sin,smoothstep=ss,fmod_loop=lambda a,b:np.mod(a,b),float2=lambda a,b:np.stack([a,b]))
    exec('def f(x,z):\n'+'\n'.join(o),d);return d['f']
C=load_map();ny,nx=C.shape[:2]
x,z=np.meshgrid(np.arange(nx)*2+1.,np.arange(ny)*2+1.)
LA=vec('MdrGlobeLat',0)(x,z);LO=vec('MdrGlobeLonOffset',0)(x,z);G=vec('MdrGlobeGreenland',0)(x,z);ing=(x>1416)&(x<2366)&(z>1964);LA=LA+G[0]*ing;LO=LO+G[1]*ing
SL=np.sin(np.clip(LA,-1.53,1.53));M=.5*np.log((1+SL)/(1-SL))
F=720/tan(radians(22.3))
def shot(h,lx,lz,sc=.5):
    b=bend(h);r=max(b,.02);RR=R0/r;w,hh=int(2560*sc),int(1440*sc);cz=lz-h*tan(TILT)
    ax=((x-lx)/W+.5)%1*W-W/2
    if b>0:
        a=ax+R0*r*LO;t=np.clip((abs(LA)-.85)/.4,0,1);t=t*t*(3-2*t);cl=min(max(r+1.55*r**3*(1-r),0),1)
        lon=a*(r*(1-t)+cl*t)/R0;sl=np.tanh(r*((1-r)*(z-935.4)/R0+r*M));cs=np.sqrt(np.maximum(1-sl*sl,0));lc=latc(lz,h);f=cs*np.cos(lon)
        n=np.stack([cs*np.sin(lon),sl*sin(lc)+f*cos(lc),sl*cos(lc)-f*sin(lc)]);k=min(b/.02,1)
        X=(1-k)*(lx+ax)+k*(lx+RR*n[0]);Y=(1-k)*9.56+k*(9.56+RR*n[1]-RR);Z=(1-k)*z+k*(lz+RR*n[2])
        face=(n[0]*(lx-X)+n[1]*(h-Y)+n[2]*(cz-Z))>0 if b>.02 else np.ones(X.shape,bool)
    else: X,Y,Z=lx+ax,np.full(x.shape,9.56),z;face=np.ones(X.shape,bool)
    dx,dy,dz=X-lx,Y-h,Z-cz;fw=-dy*cos(TILT)+dz*sin(TILT);u=(w/2+dx/fw*F*sc);v=(hh/2-(dz*cos(TILT)+dy*sin(TILT))/fw*F*sc)
    if b>.02:
        im=view(h,lz,(-1280,-720,1280,720),w)[:hh].copy()
        if im.shape[0]<hh: im=np.pad(im,((0,hh-im.shape[0]),(0,0),(0,0)))
    else: im=np.zeros((hh,w,3),'uint8')
    if b<=.02: im[(im.sum(2)>0)]=(10,34,60)
    for du,dv in((0,0),(.8,0),(0,.8),(.8,.8),(1.6,0),(0,1.6),(1.6,1.6)) if h<1500 else ((0,0),(.7,0),(0,.7),(.7,.7)):
        ui=np.floor(u+du-.4).astype(int);vi=np.floor(v+dv-.4).astype(int);g=face&(ui>=0)&(ui<w)&(vi>=0)&(vi<hh)&(fw>0);im[vi[g],ui[g]]=C[g]
    return im


if __name__=='__main__':
    shots=[shot(*map(float,v.split(','))) for v in sys.argv[2:]]
    Image.fromarray(np.concatenate(shots,1)).save(sys.argv[1])
    print('%d vistas en %s'%(len(shots),sys.argv[1]))
