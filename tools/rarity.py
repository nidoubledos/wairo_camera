# 345色のレア度（★1〜5）を計算するスクリプト。
# 使い方: pip install numpy pillow scikit-image して  python3 tools/rarity.py index.html 800000
# 結果の tier を index.html の RAR と data/colors.tsv の rarity に入れています。
import numpy as np, re, json, os, sys, skimage
from PIL import Image
def load_cols(path):
    s=open(path,encoding='utf-8').read()
    m=re.search(r'const C=(\[\[.*?\]\]);',s)
    return json.loads(m.group(1))
def lin(v):
    v=v/255.0
    return np.where(v<=0.04045,v/12.92,((v+0.055)/1.055)**2.4)
def rgb2lab(rgb):
    R,G,B=[lin(rgb[...,i]) for i in range(3)]
    x=(R*.4124+G*.3576+B*.1805)/.95047; y=R*.2126+G*.7152+B*.0722; z=(R*.0193+G*.1192+B*.9505)/1.08883
    f=lambda t: np.where(t>0.008856,np.cbrt(t),7.787*t+16/116)
    x,y,z=f(x),f(y),f(z)
    return np.stack([116*y-16,500*(x-y),200*(y-z)],-1)
def lab2rgb(lab):
    L,a,b=lab[...,0],lab[...,1],lab[...,2]
    fy=(L+16)/116; fx=fy+a/500; fz=fy-b/200
    inv=lambda t: np.where(t>0.206893,t**3,(t-16/116)/7.787)
    x=inv(fx)*.95047; y=inv(fy); z=inv(fz)*1.08883
    R= 3.2406*x-1.5372*y-0.4986*z; G=-0.9689*x+1.8758*y+0.0415*z; B=0.0557*x-0.2040*y+1.0570*z
    def g(c):
        return np.where(c<=0.0031308,12.92*c,1.055*np.clip(c,0,None)**(1/2.4)-0.055)
    return np.stack([g(R),g(G),g(B)],-1)*255
def de00(l1,l2):
    L1,a1,b1=l1[...,0],l1[...,1],l1[...,2]; L2,a2,b2=l2[...,0],l2[...,1],l2[...,2]
    rad=np.pi/180
    C1=np.hypot(a1,b1);C2=np.hypot(a2,b2);Cb=(C1+C2)/2;G=.5*(1-np.sqrt(Cb**7/(Cb**7+25**7)))
    ap1=a1*(1+G);ap2=a2*(1+G);Cp1=np.hypot(ap1,b1);Cp2=np.hypot(ap2,b2)
    h1=np.degrees(np.arctan2(b1,ap1))%360;h2=np.degrees(np.arctan2(b2,ap2))%360
    dL=L2-L1;dC=Cp2-Cp1;prod=Cp1*Cp2
    dh=h2-h1;dh=np.where(dh>180,dh-360,np.where(dh<-180,dh+360,dh));dh=np.where(prod==0,0,dh)
    dH=2*np.sqrt(prod)*np.sin(dh*rad/2)
    Lb=(L1+L2)/2;Cpb=(Cp1+Cp2)/2
    hs=h1+h2
    hb=np.where(np.abs(h1-h2)>180,(hs+np.where(hs<360,360,-360))/2,hs/2);hb=np.where(prod==0,hs,hb)
    T=1-.17*np.cos((hb-30)*rad)+.24*np.cos(2*hb*rad)+.32*np.cos((3*hb+6)*rad)-.2*np.cos((4*hb-63)*rad)
    dT=30*np.exp(-(((hb-275)/25)**2));Rc=2*np.sqrt(Cpb**7/(Cpb**7+25**7))
    Sl=1+.015*(Lb-50)**2/np.sqrt(20+(Lb-50)**2);Sc=1+.045*Cpb;Sh=1+.015*Cpb*T;Rt=-np.sin(2*dT*rad)*Rc
    return np.sqrt((dL/Sl)**2+(dC/Sc)**2+(dH/Sh)**2+Rt*(dC/Sc)*(dH/Sh))
def nearest(labs,clab,chunk=20000):
    idx=np.empty(len(labs),int);dist=np.empty(len(labs))
    for s in range(0,len(labs),chunk):
        d=de00(labs[s:s+chunk,None,:],clab[None,:,:])
        idx[s:s+chunk]=d.argmin(1);dist[s:s+chunk]=d.min(1)
    return idx,dist

cols=load_cols(sys.argv[1])
crgb=np.array([[int(h[i:i+2],16) for i in (1,3,5)] for _,_,h in cols],float); clab=rgb2lab(crgb)
rng=np.random.default_rng(20261220)
d=os.path.join(os.path.dirname(skimage.__file__),'data')
px=np.concatenate([np.asarray(Image.open(os.path.join(d,f)).convert('RGB').resize((160,120))).reshape(-1,3).astype(float) for f in ['astronaut.png','chelsea.png','coffee.png','rocket.jpg','motorcycle_left.png']])
plab=rgb2lab(px)
def ingamut(lab):
    rgb=lab2rgb(lab); ok=np.all((rgb>=-0.5)&(rgb<=255.5),1)&(lab[:,0]>0)&(lab[:,0]<100); return np.clip(rgb[ok],0,255)
def model(n):
    L=rng.normal(50,25,n*3); C=rng.gamma(1.5,16,n*3); h=rng.uniform(0,2*np.pi,n*3)
    return ingamut(np.stack([L,C*np.cos(h),C*np.sin(h)],-1))[:n]
def kde(n):
    lab=plab[rng.integers(0,len(plab),n*2)]+rng.normal(0,4,(n*2,3))
    return ingamut(lab)[:n]
def clip_white(n): return np.clip(255-np.abs(rng.normal(0,5,(n,3))),0,255)
def clip_black(n): return np.clip(np.abs(rng.normal(0,5,(n,3))),0,255)
N=int(sys.argv[2]) if len(sys.argv)>2 else 400000
parts=[kde(int(N*.42)),model(int(N*.42)),rng.uniform(0,255,(int(N*.12),3)),clip_white(int(N*.02)),clip_black(int(N*.02))]
s=np.concatenate(parts); N=len(s)
idx,dist=nearest(rgb2lab(s),clab)
hit=np.bincount(idx[dist<=10],minlength=len(cols))/N
o=np.argsort(-hit,kind='stable'); rank=np.empty(len(cols),int); rank[o]=np.arange(len(cols))
cut=np.cumsum([.35,.30,.20,.10])*len(cols)
tier=1+np.searchsorted(cut,rank,side='right')
json.dump({'tier':tier.tolist(),'hit':hit.tolist()},open('rarity.json','w'))
print('N',N,'per tier',np.bincount(tier)[1:])
for t in range(1,6):
    m=np.where(tier==t)[0]; print(t,'hit/1e4 range',round(hit[m].min()*1e4,2),round(hit[m].max()*1e4,2),' '.join(cols[i][0] for i in m[np.argsort(-hit[m])][:14]))
