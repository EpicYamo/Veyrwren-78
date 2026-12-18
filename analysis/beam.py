"""Coupled half-wing Euler-Bernoulli FE model. See METHODS.md for scope.

Only positive, symmetric, static bending. A comparison of load paths, not a
failure load, flight clearance or certified load rating. Units N, mm, MPa.
"""
from dataclasses import dataclass,asdict,replace
from pathlib import Path
from functools import lru_cache
import math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from sections import DOMAINS,STRUCTURE,get_sections

G=.00980665                  # N per gram
FACES=('W01R','W02R')
Y0,Y1,Y2,Y3=30.22,178.89,179.11,389.1
LIFT=np.loadtxt(Path(__file__).with_name('lift.csv'),delimiter=',',skiprows=1)
HARD=[(1.7013,179.),(.8812,179.),(2.9118,224.7),(8.4,215.7),(.6,233.2),(.448,235.3),(.4285,233.7)]
LANDMARKS=[0.,3.,6.,29.,Y0,47.6,58.4,78.,94.,97.,102.,102.23,107.23,154.5,161.,175.,
           178.29,Y1,Y2,179.71,197.,199.,199.6,203.5,204.,210.,240.2,260.74,316.,Y3]
SPAN_TIE=(('P03','W01R',Y0,102.,7.8),('P04','W01R',Y0,78.,4.2),
          ('P16R','W01R',154.5,Y1,4.),('P16R','W02R',Y2,203.5,4.),
          ('P17R','W01R',161.,Y1,4.2),('P17R','W02R',Y2,197.,4.2))
TUBE_TIE=(('tube','P03',0.,3.,2.),('tube','P03',97.,102.,2.),
          ('tube','W01R',107.23,175.,2.))

@dataclass(frozen=True)
class Case:
    mass:float=536.920          # total aircraft in g BEFORE optional tube
    lw_density:float=.80       # g/cm^3 for wing inertia relief only
    foam:float=850.            # assumed effective span modulus, MPa
    pla:float=2300.
    wall:float=.455
    bore:float=0.              # >0 adds one 5 mm OD x 350 mm tube
    carbon:float=25000.        # longitudinal effective flexural modulus, MPa
    connection:str='bonded'    # bonded, guides, loose
    bond:float=1.              # includes compliance of printed walls
    root:float=1.              # root face stiffness scale, 0 leaves both keys
    seam:float=1.              # panel splice stiffness scale, 0 leaves both keys
    pattern:str='vlm'
    relief:bool=True
    @property
    def tube_mass(self):
        # Illustrative density 1.50 g/cm^3, no adhesive credit or penalty
        return 350.*math.pi/4*(25.-self.bore**2)*.00150 if self.bore else 0.
    @property
    def auw(self):return self.mass+self.tube_mass

def beam_matrix(EI,h):
    return EI/h**3*np.array([[12.,6*h,-12.,6*h],[6*h,4*h*h,-6*h,2*h*h],
                            [-12.,-6*h,12.,-6*h],[6*h,2*h*h,-6*h,4*h*h]])

def shape(h,x):
    """Cubic Hermite shape functions at fraction x."""
    return np.array([1.-3*x*x+2*x**3,h*x*(1.-x)**2,3*x*x-2*x**3,h*(x**3-x*x)])

def grid(max_length):
    pts=[]
    for a,b in zip(LANDMARKS,LANDMARKS[1:]):
        pts.extend(np.linspace(a,b,math.ceil((b-a)/max_length)+1)[:-1])
    return np.array(pts+[Y3])

@lru_cache(maxsize=8)
def geometry(max_length):
    yy=grid(max_length)
    slices=get_sections()
    mid=(yy[:-1]+yy[1:])/2
    sections={}
    for k,st in slices.items():
        a,b=DOMAINS[k]
        for i in np.where((mid>a)&(mid<b))[0]:
            p,bays,J=st.at(mid[i],True)
            sections[k,i]=(p,bays,J)
    return yy,sections

def load_weights(a,b,pattern):
    # All lift is conservatively allocated to the two exposed wings.
    if pattern=='vlm':
        edges=np.r_[LIFT[:,0],LIFT[-1,1]]
        cum=np.r_[0.,np.cumsum(LIFT[:,2])]
        def cdf(y):return np.interp(y,edges,cum)
    elif pattern=='uniform':
        def cdf(y):return y
    elif pattern=='ellipse':
        def cdf(y):
            r=y/390.
            return r*np.sqrt(1.-r*r)+np.arcsin(r)
    elif pattern=='outer':
        def cdf(y):return ((y-Y0)/(Y3-Y0))**2
    else:raise ValueError(pattern)
    f=cdf(b)-cdf(a)
    return f/f.sum()

def solve(case=Case(),step=1.,trace=False):
    """One unit of normal load. Scale forces, stresses and deflection linearly."""
    assert case.mass>0 and case.pla>0 and case.foam>0 and case.wall>0
    assert 0<=case.bore<5. and case.connection in ('bonded','guides','loose')
    t=case.bore>0 and case.connection!='loose'
    keys=STRUCTURE+(('tube',) if t else ())
    yy,sections=geometry(float(step))
    mids=(yy[:-1]+yy[1:])/2
    hs=np.diff(yy)
    node={};labels=[]
    for k in keys:
        start,stop=DOMAINS[k]
        for i in np.where((yy>=start)&(yy<=stop))[0]:
            node[k,i]=len(labels);labels.extend([(k,i,'w'),(k,i,'rot')])
    def pos(k,y):return node[k,int(np.searchsorted(yy,y))]
    N=len(labels)
    f=np.zeros(N);ix=[];jx=[];val=[]
    def add(dofs,matrix):
        ix.extend(np.repeat(dofs,len(dofs)));jx.extend(np.tile(dofs,len(dofs)));val.extend(matrix.ravel())
    def link(a,b,stiff):
        if stiff:add([a,b],stiff*np.array([[1.,-1.],[-1.,1.]]))
    elements=[];joints=[]
    for k in keys:
        start,stop=DOMAINS[k]
        E=case.foam if k in FACES else case.pla
        if k=='tube':E=case.carbon
        for i in np.where((mids>=start)&(mids<=stop))[0]:
            h=hs[i]
            if k=='tube':
                p=[math.pi/4*(25-case.bore**2),178.,2.3,math.pi/64*(625-case.bore**4),-.2,4.8]
                bays=[]
            else:
                p,bays,_=sections[k,i]
            area,xc,zc,I,zlo,zhi=p
            scale=case.wall/.455 if k in FACES else 1.
            K=beam_matrix(E*I*scale,h)
            d=node[k,i]
            add(range(d,d+4),K)
            elements.append((k,i,d,K,E,I*scale,zc-zlo,zhi-zc,bays))
    # One support at each sidewall collar centre on a full, symmetric through-key.
    clamped=[pos('P03',0.)+1,pos('P04',0.)+1,pos('P03',29.),pos('P04',29.)]
    if t:clamped.append(pos('tube',0.)+1)
    # Effective face springs include the compliance of the adjacent wall.
    root_w=2000.*case.root*case.bond
    root_r=160000.*case.root*case.bond
    seam_w=20000.*case.seam*case.bond
    seam_r=1800000.*case.seam*case.bond
    rt=pos('W01R',Y0)
    j1=pos('W01R',Y1);j2=pos('W02R',Y2)
    add([rt,rt+1],np.diag([root_w,root_r]))
    # Common section at the midpoint of the physical 0.22 mm glue gap.
    edge=np.array([[1.,.11,-1.,.11],[0.,1.,0.,-1.]])
    add([j1,j1+1,j2,j2+1],edge.T@np.diag([seam_w,seam_r])@edge)
    couplers=list(SPAN_TIE)
    if t:couplers.extend(TUBE_TIE if case.connection=='bonded' else TUBE_TIE[:2])
    # Distributed elastic bedding between parallel beam centre lines.
    # Three Gauss points per span interval, only where a real sleeve exists.
    for k,l,a,b,width in couplers:
        for i in np.where((mids>a)&(mids<b))[0]:
            d=node[k,i];e=node[l,i];h=hs[i]
            for f0,wt in ((.1127016653792583,5/18),(.5,4/9),(.8872983346207417,5/18)):
                v=shape(h,f0);B=np.r_[v,-v]
                spec=130.*case.bond*width
                add([*range(d,d+4),*range(e,e+4)],(h*wt*spec)*np.outer(B,B))
                joints.append((k,l,d,e,v,yy[i]+h*f0,spec/width,h*wt*width))
    loaded=[i for i,y in enumerate(mids) if (Y0<y<Y1 or Y2<y<Y3)]
    frac=load_weights(yy[loaded],yy[np.array(loaded)+1],case.pattern)
    gross=case.auw*G*.5
    def skin(i):return 'W01R' if mids[i]<Y1 else 'W02R'
    def distributed(k,i,p):
        h=hs[i];a=node[k,i]
        f[a:a+4]+=p*np.array([.5,h/12.,.5,-h/12.])
    for i,w in zip(loaded,frac):
        distributed(skin(i),i,w*gross)
    def point(y,p):
        # Adjacent key inertia is lumped onto the nearest skin section.
        if Y1<y<Y2:y=Y1 if y<=179. else Y2
        y=min(Y3,max(Y0,y))
        index=min(len(mids)-1,np.searchsorted(yy,y,side='right')-1)
        if y==Y1:index-=1
        d=node[skin(index),index]
        f[d:d+4]+=p*shape(hs[index],(y-yy[index])/hs[index])
    if case.relief:
        for i in loaded:
            A=sections[skin(i),i][0][0]
            distributed(skin(i),i,-A*hs[i]*case.lw_density*.001*G)
        for g,y in HARD:point(y,-G*g)
        for g,y in ((4.1768,278.1),(3.5441,389.4)):point(y,-G*g*case.lw_density/.62)
        for k,m in [('P03',9.0078),('P04',3.8185),('tube',case.tube_mass)]:
            if not m:continue
            stop=DOMAINS[k][1]
            for i in np.where((mids>29.)&(mids<stop))[0]:
                q=-hs[i]*G*m/(2*stop)
                if k=='tube' and not t:point(mids[i],q)
                else:distributed(k,i,q)
    K=coo_matrix((val,(ix,jx)),shape=(N,N)).tocsc()
    free=np.setdiff1d(np.arange(N),clamped)
    u=np.zeros(N)
    A=K[free,:][:,free]
    fac=splu(A)
    u[free]=fac.solve(f[free])
    residual=K@u-f
    load=f[::2].sum()
    root_moment=sum(f[i]*(yy[labels[i][1]]-29.)+f[i+1] for i in range(0,N,2))
    reaction=residual[clamped]
    r0=-root_w*u[rt]
    m0=-root_r*u[rt+1]
    # Reactions in N or N mm at the external constraints only.
    balance=load+r0+reaction[2:4].sum()
    error_m=root_moment+m0+r0*(Y0-29.)+reaction[0]+reaction[1]+(reaction[-1] if t else 0.)
    assert abs(balance)<.0001 and abs(error_m)<.04 and abs(residual[free]).max()<2.e-5, (balance,error_m,abs(residual[free]).max())
    tr=[];peaks={};buck=[];bond=[];rotation=[]
    for k,i,d,ke,E,I,bot,top,bays in elements:
        # Curvature recovered at both ends. Sign is positive for upper skin compression.
        h=hs[i]
        delw=u[d+2]-u[d]
        a=(6*delw/h-4*u[d+1]-2*u[d+3])/h
        b=(-6*delw/h+2*u[d+1]+4*u[d+3])/h
        for curv,y in ((a,yy[i]),(b,yy[i+1])):
            stress=abs(curv)*E*max(bot,top)
            if stress>peaks.get(k,(0.,))[0]:peaks[k]=(stress,y)
        if k in FACES:
            for width,z,left,right in bays:
                if width<8 or z<=.2 or (a+b)<=0:continue
                flat=4*math.pi**2/(12*(1-.33**2))*(case.wall/width)**2
                demand=(a+b)*.5*z
                buck.append((flat/demand,k,mids[i],width,left,right,flat,demand))
        if trace:
            tr.append([k,yy[i],yy[i+1],.5*(u[d]+u[d+2]),I,(a+b)*.5*E*I,
                       -.5*(a+b)*E*top,.5*(a+b)*E*bot])
    for k,l,d,e,v,y,stiff,area in joints:
        sigma=(v@(u[d:d+4]-u[e:e+4]))*stiff
        bond.append((abs(sigma),k,l,y,sigma*area))
    seam=np.diag([seam_w,seam_r])@edge@u[[j1,j1+1,j2,j2+1]]
    result=dict(auw=case.auw,extra=case.tube_mass,force=gross,net=load,
              arm=mids[loaded]@frac-29.,moment=root_moment,tip=u[pos('W02R',Y3)],
              slope=np.degrees(u[pos('W02R',Y3)+1]),peak=peaks,
              roots=[-r0,-m0],splice=seam.tolist(),bearing=max(bond),
              buckling=min(buck),residual_N=abs(balance),residual_Nmm=abs(error_m),
              dof=N,mesh=step)
    if trace:
        result.update(field=tr,transfer=bond,bays=sorted(buck))
    return result

if __name__=='__main__':
    for mode in ({},{'root':0.,'seam':0.},{'pattern':'uniform','relief':False}):
        for bore in (0.,3.,4.):
            c=Case(bore=bore,**mode)
            z=solve(c,1.)
            print(mode,bore,'Nmm',round(z['moment'],2),'tip',round(z['tip'],2),
                  'stresses',[(k,round(v[0],2))for k,v in z['peak'].items()],
                  'flat',np.round([z['buckling'][i]for i in (0,2,3)],2),
                  'bed',round(z['bearing'][0],3),'face Nmm',np.round([z['roots'][1],z['splice'][1]],1))
