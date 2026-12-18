"""Rebuild local simulation tables from the included STL files, with no CAD edits."""
from pathlib import Path
import argparse,csv
from dataclasses import replace
import numpy as np
from beam import Case,solve,beam_matrix,G
from sections import get_sections,get_triangles,Slices
from shapely.geometry import Polygon,MultiLineString
from shapely.ops import polygonize
from shapely import symmetric_difference_all

def region(body,y):
    a,b=body.at(y,'segments')
    rings=polygonize(MultiLineString(np.round(np.stack((a,b),1),5).tolist()))
    shape=symmetric_difference_all([Polygon(p.exterior) for p in rings]).buffer(0)
    assert abs(shape.area/body.at(y)[0]-1)<.001
    return shape

def modulus(g):
    I=0.
    z0=g.centroid.y
    for part in (g.geoms if hasattr(g,'geoms') else [g]):
        for i,ring in enumerate([part.exterior,*part.interiors]):
            x,z=np.array(ring.coords).T
            z-=z0
            v=(z[:-1]**2+z[:-1]*z[1:]+z[1:]**2)*(x[:-1]*z[1:]-x[1:]*z[:-1])
            I+=(-1 if i else 1)*abs(v.sum()/12.)
    return I/max(g.bounds[3]-z0,z0-g.bounds[1])

def contacts():
    s=get_sections()
    p=region(Slices(get_triangles('P02')),29.99)
    a=region(s['W01R'],30.23)&p
    b=region(s['W01R'],178.88)&region(s['W02R'],179.12)
    return a.area,modulus(a),b.area,modulus(b)

def cases():
    d={}
    for label,c in [('nominal',Case()),('no-face',Case(root=0,seam=0)),
        ('uniform',Case(pattern='uniform',relief=False)),('ellipse',Case(pattern='ellipse')),
        ('no-relief',Case(relief=False)),('outboard',Case(pattern='outer',relief=False)),
        ('soft-thin',Case(wall=.40,foam=450,pla=1650,bond=.25)),
        ('stiff-thick',Case(wall=.50,foam=1350,pla=2800,bond=4.)),
        ('soft-joint',Case(bond=.1)),('firm-joint',Case(bond=10.)),
        ('lost-root',Case(root=0)),('lost-seam',Case(seam=0)),
        ('light',Case(mass=509.387,lw_density=.62)),('pan-tilt',Case(mass=574.558)),
        ('light-pack',Case(mass=463.434)),('tall-skids',Case(mass=539.682)),
        ('uniform-no-face',Case(pattern='uniform',relief=False,root=0,seam=0))]:
        for b in (0.,3.,4.):
            d[f'{label}-{int(b)}']=replace(c,bore=b)
    for b in (3.,4.):
        for kind in ['loose','guides']:
            d[f'{kind}-{int(b)}']=Case(bore=b,connection=kind)
        for E in [20000.,30000.,100000.]:
            d[f'E{int(E/1000)}-{int(b)}']=Case(bore=b,carbon=E)
        c=Case(bore=b)
        d[f'equal-mass-{int(b)}']=replace(c,mass=c.mass-c.tube_mass)
    return d

def row(name,c,contact,step=1.,trace=None):
    ar,zr,as_,zs=contact
    z=solve(c,step,trace=trace is not None)
    if trace is not None:trace[name]=z
    peak=z['peak'];b=z['buckling']
    return dict(case=name,mass_g=c.auw,tube_ID_mm=c.bore,tube_E_MPa=c.carbon if c.bore else 0,
        engagement=c.connection if c.bore else 'absent',joint_multiplier=c.bond,
        root_multiplier=c.root,seam_multiplier=c.seam,skin_E_MPa=c.foam,PLA_E_MPa=c.pla,
        skin_mm=c.wall,pattern=c.pattern,inertia_relief=c.relief,
        lift_per_side_N=z['force'],net_per_side_N=z['net'],M_at_Y29_Nmm=z['moment'],
        tip_mm=z['tip'],tip_slope_deg=z['slope'],
        **{k+'_MPa':peak.get(k,(0.,))[0]for k in ['P03','P04','P16R','P17R','W01R','W02R','tube']},
        root_face_MPa=abs(z['roots'][1])/zr,root_shear_MPa=abs(z['roots'][0])/ar,
        panel_face_MPa=abs(z['splice'][1])/zs,panel_shear_MPa=abs(z['splice'][0])/as_,
        bed_MPa=z['bearing'][0],bed_connection=z['bearing'][1]+'/'+z['bearing'][2],
        bed_Y_mm=z['bearing'][3],flat_index_g=b[0],flat_station_mm=b[2],flat_bay_mm=b[3],
        flat_lift_N=2*z['force']*b[0],flat_kgf=2*z['force']*b[0]/(G*1000),
        dof=z['dof'],residual_N=z['residual_N'],residual_Nmm=z['residual_Nmm'])

def write(file,values):
    with file.open('w',encoding='utf8',newline='')as f:
        table=csv.DictWriter(f,fieldnames=values[0].keys(),lineterminator='\n')
        table.writeheader()
        for r in values:table.writerow({k:format(float(v),'.9g') if isinstance(v,(float,np.floating))else v for k,v in r.items()})

def validate():
    # Tip force plus uniform line load on a cantilever.
    L=186.;EI=1.20e6;P=2.;q=.016
    u=np.linalg.solve(beam_matrix(EI,L)[2:,2:],[P+q*L*.5,-q*L**2/12])
    theory=[P*L**3/(3*EI)+q*L**4/(8*EI),P*L**2/(2*EI)+q*L**3/(6*EI)]
    assert np.allclose(u,theory,rtol=1e-11)
    j=get_sections()
    I=j['P03'].at(45.)[3]
    assert abs(I/((7.8*10.6**3-6.0*8.2**3)/12.)-1)<.00002
    assert abs(j['P16R'].at(160.)[3]-4*7**3/12)<.01
    print('Cantilever and exact section checks passed',round(I,4))

def generate(output):
    output.mkdir(exist_ok=True,parents=True)
    validate()
    joints=contacts()
    print('Area and section modulus at root and splice',np.round(joints,2),flush=True)
    records=[];traces={}
    for name,c in cases().items():
        trace=traces if name.startswith('nominal-') else None
        x=row(name,c,joints,1.,trace)
        records.append(x)
        if name.startswith(('nominal','no-face','uniform-','soft-thin')):
            print(name,round(x['tip_mm'],3),round(x['flat_index_g'],3),flush=True)
    write(output/'cases.csv',records)
    fields=[]
    for k,z in traces.items():
        for ob,lo,hi,defl,I,M,up,down in z['field']:
            fields.append(dict(case=k,part=ob,Y_start_mm=lo,Y_end_mm=hi,w_mm=defl,I_mm4=I,M_Nmm=M,top_MPa=up,bottom_MPa=down))
    write(output/'beam-field.csv',fields)
    points=[]
    for v in records[:9]:
        for n in (1.,1.5,2.,2.5,3.,4.):
            d=dict(case=v['case'],load_g=n,lift_N=2*n*v['lift_per_side_N'],equivalent_kgf=n*v['mass_g']*.001,
                   per_side_kgf=n*v['mass_g']*.0005,flat_flag=bool(n>=v['flat_index_g']))
            for k in ('M_at_Y29_Nmm','tip_mm','P03_MPa','W01R_MPa','W02R_MPa','P16R_MPa','P17R_MPa','tube_MPa','root_face_MPa','panel_face_MPa','bed_MPa'):
                d[k]=v[k]*n
            points.append(d)
    write(output/'loads.csv',points)
    mesh=[]
    for h in [4.,2.,1.,.5]:
        for k in ['nominal-0','nominal-3','no-face-0','uniform-0']:
            x=row(k,cases()[k],joints,h)
            mesh.append(dict(step_mm=h,**{a:x[a] for a in ['case','dof','tip_mm','P03_MPa','bed_MPa','flat_index_g','residual_N','residual_Nmm']}))
    write(output/'mesh-check.csv',mesh)
    for name in ['nominal-0','nominal-3','no-face-0','uniform-0']:
        m=[r for r in mesh if r['case']==name]
        assert abs(m[-2]['tip_mm']/m[-1]['tip_mm']-1)<.01
    print(len(records),'cases',len(mesh),'mesh checks',len(fields),'elements',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=Path('scratch-results'))
    generate(p.parse_args().out)
