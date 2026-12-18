"""Thin-wall section properties from oriented, binary millimetre STL files.

No rasterization. Each cut is reduced by signed Green integrals. The model
uses x aft, y outboard on the right wing, z up. All units are N, mm and MPa.
"""
from pathlib import Path
import json
import numpy as np

HERE = Path(__file__).resolve().parent
STRUCTURE = ('P03','P04','W01R','W02R','P16R','P17R')
DOMAINS = dict(P03=(0.,102.), P04=(0.,78.), W01R=(30.22,178.89),
               W02R=(179.11,389.10), P16R=(154.5,203.5), P17R=(161.,197.))
DOMAINS['tube'] = (0.,175.)

def get_triangles(key):
    info = json.loads((HERE/'assembly.json').read_text(encoding='utf-8'))[key]
    binary = (HERE/info['file']).read_bytes()
    count = int.from_bytes(binary[80:84], 'little')
    assert len(binary) == 84+50*count
    verts = np.frombuffer(binary, dtype=[('normal','<3f4'),('xyz','<f4',(3,3)),('pad','<u2')],offset=84)['xyz'].astype(float)
    return verts @ np.array(info['rotation']).T + np.array(info['translation'])

class Slices:
    def __init__(self, triangles):
        self.triangles=np.asarray(triangles,dtype='d')
        self.lo=self.triangles[:,:,1].min(1)
        self.hi=self.triangles[:,:,1].max(1)
        self.events=np.unique(np.round(triangles[:,:,1],5))

    def at(self,y,inspect=False):
        # Move off vertex planes to keep half-open boundaries deterministic.
        if np.min(abs(self.events-y))<1.e-5:
            y+=1.7e-5
        q=self.triangles[(self.lo<y)&(self.hi>y)]
        a=q.reshape(-1,3)
        b=q[:,[1,2,0],:].reshape(-1,3)
        def intersect(mask):
            u=a[mask];v=b[mask]
            p=u+((y-u[:,1])/(v[:,1]-u[:,1]))[:,None]*(v-u)
            return p[:,[0,2]]
        ab=a[:,1]<y
        ba=b[:,1]<y
        s=intersect(ab & ~ba)
        e=intersect(~ab & ba)
        assert len(s)==len(e)>0
        x,z=s.T
        u,w=e.T
        det=x*w-u*z
        area=det.sum()/2
        zbar=((z+w)*det).sum()/(6*area)
        xbar=((x+u)*det).sum()/(6*area)
        ix=((z*z+z*w+w*w)*det).sum()/12.-area*zbar*zbar
        assert area*ix>0
        props=np.array([abs(area),xbar,zbar,abs(ix),min(z.min(),w.min()),max(z.max(),w.max())])
        if not inspect:
            return props
        # Interior galleries provide a proxy for distances between skin supports.
        if inspect=='segments':return s,e
        join={tuple(t):k for k,t in enumerate(np.round(s,6))}
        if len(join)!=len(s) or any(tuple(t) not in join for t in np.round(e,6)):
            from scipy.spatial import cKDTree
            distance,next_id=cKDTree(s).query(e)
            assert distance.max()<.0001
        else:
            next_id=[join[tuple(t)] for t in np.round(e,6)]
        todo=set(range(len(s)))
        bays=[]
        torsion=[]
        while todo:
            first=todo.pop()
            ring=[first]
            i=next_id[first]
            while i!=first:
                todo.remove(i)
                ring.append(i)
                i=next_id[i]
            signed=det[ring].sum()/2
            if signed*area<0 and abs(signed)>0.1:
                p=s[ring]
                perimeter=np.linalg.norm(p-e[ring],axis=1).sum()
                # Isolated closed-cell estimate for torsion. No credit for open cavities.
                torsion.append(4.*signed**2*.455/perimeter)
                left,right=p[:,0].min(),p[:,0].max()
                middle=.5*(left+right)
                a1,b1=x[ring],u[ring]
                mask=(a1<middle)!=(b1<middle)
                m=np.asarray(ring)[mask]
                if len(m)>1:
                    top=(z[m]+(w[m]-z[m])*(middle-x[m])/(u[m]-x[m])).max()
                    bays.append([right-left,top+.455-zbar,left,right])
        return props,bays,sum(torsion)

def get_sections():
    return {k:Slices(get_triangles(k)) for k in STRUCTURE}

if __name__=='__main__':
    for name,slicer in get_sections().items():
        a,b=DOMAINS[name]
        for y in ([a+.1,(a+b)/2,b-.1] if name[0]=='P' else np.linspace(a+1,b-1,7)):
            p,bays,torsion=slicer.at(y,True)
            print(name,round(y,1),'A/I',p[[0,3]].round(1),'widths',np.round([r[0]for r in sorted(bays)],1),'J',round(torsion,1))
