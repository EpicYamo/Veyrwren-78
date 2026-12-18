"""Small-angle vortex-lattice strip weights for the beam load shape.

Flat planform, unit incidence derivative. Circulation is summed per span strip.
Only the exposed wing is retained, then normalized to one half of total lift.
Uses no aerodynamic database. Coordinates and lengths in mm.
"""
from pathlib import Path
import numpy as np

def strip_weights(n=80,m=12):
    assert n%2==0
    edge=np.linspace(0,np.pi,m+1)
    u=(1-np.cos(edge))/2
    ys=390.*np.sin(np.linspace(-np.pi/2,np.pi/2,n+1))
    # Match the edge of the first exposed strip to the actual wing root.
    y=ys.copy()
    j=np.argmin(abs(y-30.22))
    y[j]=30.22
    y[n-j]=-30.22
    def xa(u):
        f=np.clip((abs(y)-30.)/360.,0.,1.)
        return (92.+148.*f[:,None])+(200.-74.*f[:,None])*u
    bound=xa(u[:-1]+.25*np.diff(u))
    ctrl=xa(u[:-1]+.75*np.diff(u))
    xcp=((ctrl[1:]+ctrl[:-1])*.5).ravel()
    ycp=np.repeat(.5*(y[1:]+y[:-1]),m)
    a,b=bound[:-1].ravel(),bound[1:].ravel()
    c,d=np.repeat(y[:-1],m),np.repeat(y[1:],m)
    def segment(x1,y1,x2,y2,X,Y):
        p=X-x1;q=Y-y1;r=X-x2;s=Y-y2
        n0=np.hypot(p,q);n1=np.hypot(r,s)
        v=p*s-r*q
        k=(x2-x1)*(p/n0-r/n1)+(y2-y1)*(q/n0-s/n1)
        return np.divide(k,4*np.pi*v,out=np.zeros_like(v),where=abs(v)>1.e-8)
    mat=np.zeros((n*m,n*m))
    for i in range(0,n*m,64):
        X=xcp[i:i+64,None];Y=ycp[i:i+64,None]
        far=195000.
        mat[i:i+64]=segment(a,c,b,d,X,Y)+segment(b,d,far,d,X,Y)+segment(far,c,a,c,X,Y)
    gamma=np.linalg.solve(mat,-np.ones(n*m)).reshape(n,m)
    force=gamma.sum(axis=1)*np.diff(y)
    assert np.max(abs(force-force[::-1]))<1.e-5 and force.min()>0
    exposed=force[j:]
    return y[j:],exposed/exposed.sum()

if __name__=='__main__':
    for N,K in ((40,5),(64,8),(80,12)):
        e,f=strip_weights(N,K)
        print(N,K,round(float(((e[:-1]+e[1:])/2-30.22)@f),3),'mm from root')
        if N==80:
            np.savetxt(Path(__file__).with_name('lift.csv'),np.column_stack((e[:-1],e[1:],f)),fmt='%.13g',delimiter=',',header='start_mm,end_mm,half_wing_fraction',comments='')
