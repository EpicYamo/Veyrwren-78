"""Paired uncertainties and a distributed reference load for a static fixture.
Results describe alternate inputs to the same FE model, not test outcomes.
"""
from pathlib import Path
from dataclasses import replace
import argparse
import numpy as np
from beam import Case, LIFT, G
from evaluate import contacts, row, write

def combinations():
    base=Case()
    weak=replace(base,wall=.40,foam=450.,pla=1650.,bond=.25)
    for label,c in [('normal',base),('compliant',weak)]:
        for option,params in [
            ('vlm',{}),('vlm_no_relief',dict(relief=False)),
            ('uniform_relief',dict(pattern='uniform')),
            ('uniform_no_relief',dict(pattern='uniform',relief=False)),
            ('keys_only',dict(root=0,seam=0)),
            ('keys_uniform_no_relief',dict(root=0,seam=0,pattern='uniform',relief=False)),
            ('moving_camera',dict(mass=574.558)),
            ('lower_mass',dict(mass=509.387,lw_density=.62))]:
            for bore in (0.,3.,4.):
                yield f'{label}-{option}-{int(bore)}',replace(c,**params,bore=bore)

def bands(grams=536.920):
    """Preserve force and first moment for piecewise-constant strip loading."""
    lo,hi,w=LIFT.T
    edges=[30.22,80.,130.,179.,230.,280.,335.,389.1]
    out=[]
    for a,b in zip(edges,edges[1:]):
        y0=np.maximum(a,lo)
        y1=np.minimum(b,hi)
        f=w*np.maximum(y1-y0,0.)/(hi-lo)
        Y=f@((y0+y1)*.5)/f.sum()
        out.append((a,b,f.sum(),Y))
    total=sum(x[2] for x in out)
    for a,b,s,y in out:
        f=s/total
        yield dict(inner_Y_mm=a,outer_Y_mm=b,force_centroid_Y_mm=y,per_side_fraction=f,
                   reference_total_mass_g=grams,one_side_zone_N=f*.5*grams*G,
                   one_side_zone_gf=f*.5*grams)

def main(out):
    out.mkdir(exist_ok=True,parents=True)
    joints=contacts()
    records=[row(k,c,joints) for k,c in combinations()]
    write(out/'combined.csv',records)
    values=list(bands())
    assert abs(sum(r['one_side_zone_gf']for r in values)-268.46)<1.e-5
    write(out/'lift-bands.csv',values)
    for r in records:
        if r['case'].startswith('compliant-'):
            print(r['case'],round(r['tip_mm'],2),round(r['flat_index_g'],3))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=Path('scratch-results'))
    main(p.parse_args().out)
