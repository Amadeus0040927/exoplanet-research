"""Reproduce former fitting limits and vary only the maximum ramp time."""
import sys,csv
from pathlib import Path
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent))
from verify import spoc,measure,model,least_squares
rows=[]
for s,ref in [(40,2397.40913),(52,2727.32554),(80,3497.15710)]:
    cad=200 if s==80 else 600
    x,y,p=measure(spoc(s),'PDCSAP_FLUX',31.2,2,ref,cad)
    for maxr in [1.,1.4,3.]:
        v=p if maxr==1 else least_squares(lambda v:model(x,v,cad)-y,p,
            bounds=([-1.5,0,2,.04,-2e4,-2e3,-200],[1.5,1e4,8,maxr,2e4,2e3,200]),x_scale='jac').x
        assert v[3]<=v[2]/2
        rows.append([s,maxr,ref+v[0]/24,v[1],v[2],v[3]])
with open(out/'bounds.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['sector','limit_hr','center_btjd','depth_ppm','T14_h','ramp_h'])
    w.writerows(rows)
