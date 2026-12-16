"""Check SuperWASP coverage under the seven-cycle S52–S80 hypothesis."""
import csv
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.constants import c
import astropy.units as u

D=Path(__file__).resolve().parent
with open(D.parent/'events.csv') as f:
    obs={int(r['sector']):r for r in csv.DictReader(f) if r['series']=='PDCSAP'}
t0=2457000+float(obs[80]['btjd'])
per=(float(obs[80]['btjd'])-float(obs[52]['btjd']))/7
e52,e80=(float(obs[k]['btjd_error_d']) for k in (52,80))
T=np.mean([float(obs[k]['T14_hr']) for k in (52,80)])
def predicted(n):
    return t0+n*per
def uncertainty(n):
    return np.hypot((1+n/7)*e80,(n/7)*e52)*1440
def save(file,head,rows):
    with (D/file).open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow(head.split(','))
        w.writerows(rows)
with fits.open(D/'wasp.fits') as h:
    assert h[0].header['OBJNAME']=='1SWASP J175225.15+373422.0'
    d=h[1].data.copy()
    hjd=h[0].header['JD_REF']+d['TMID']/86400.
# Assume the HJD clock is UTC. Add the time-scale offset and the Sun's
# barycentric projection. Interpolate the latter on a daily grid.
direction=SkyCoord(268.104987,37.572785,unit='deg').cartesian.xyz.value
grid=np.arange(np.floor(hjd.min()),np.ceil(hjd.max())+1)
sun=get_body_barycentric('sun',Time(grid,format='jd',scale='utc')).xyz
proj=direction@(sun/c).to_value(u.day)
bjd=Time(hjd,format='jd',scale='utc').tdb.jd+np.interp(hjd,grid,proj)
print('N, BJD-HJD seconds',len(bjd),np.percentile((bjd-hjd)*86400,[0,100]))
coverage=[]
for n in range(-67,-51):
    x=(bjd-predicted(n))*24
    night=abs(x)<10
    if not night.any():continue
    coverage.append([n,predicted(n),uncertainty(n),night.sum(),x[night].min(),x[night].max(),
                     (abs(x)<T/2).sum(),((x< -T/2)&night).sum(),((x>T/2)&night).sum()])
save('coverage.csv','cycle,center_bjd_tdb,formal_err_min,within10h,first_h,last_h,inside,before,after',coverage)
print(coverage)
for file in sorted(D.glob('kelt_*.tbl')):
    vals=np.loadtxt(file,skiprows=15)
    dx=(vals[:,0]-t0+per/2)%per-per/2
    print(file.name,len(dx),np.sum(abs(dx)*24<T/2),np.sum(abs(dx)*24<10),np.min(abs(dx)*24))
# Only one night covers both the core and adjacent baseline.
n=-53
idx=np.where(abs(bjd-predicted(n))<10/24)[0]
idx=idx[np.argsort(bjd[idx])]
ids=d['IMAGEID'][idx]
assert len(set(ids))==len(ids)
x=24*(bjd[idx]-predicted(n))
files=sorted(D.glob('comp*.fits'))
assert len(files)==8
def normalize(v):
    return 1e3*(v/np.nanmedian(v)-1)
def data(series):
    controls=[]
    for path in files:
        a=fits.getdata(path,1)
        mask=(a[series]>0)&np.isfinite(a[series])&(a['FLAG']==32)
        y=dict(zip(a['IMAGEID'][mask],a[series][mask].astype(float)))
        row=np.array([y.get(i,np.nan) for i in ids])
        assert np.isfinite(row).sum()>=len(ids)*.7
        controls.append(normalize(row))
    raw=d[series][idx].astype(float)
    raw[(raw<=0)|(d['FLAG'][idx]!=32)]=np.nan
    return normalize(raw),np.array(controls)
def template(offset=0):
    return np.clip((T/2-abs(x-offset))/.5,0,1)
def test(y,offset=0,slope=True):
    m=np.isfinite(y)
    # Estimate the depth linearly, allowing *either* sign. Fixed timing.
    M=np.column_stack((np.ones(len(x)),x,-template(offset)))[:,[0,1,2] if slope else [0,2]][m]
    W=np.linalg.pinv(M)
    p=W@y[m]
    r=y[m]-M@p
    bins=np.floor((x[m]-x.min())*2).astype(int)
    se=np.linalg.norm(np.bincount(bins,weights=W[-1]*r/np.sqrt(1-(M*W.T).sum(1))))
    return [p[-1],se,np.std(r)]
summary=[]
night=[bjd[idx],x,template()]
for series in ['TAMFLUX2','FLUX2']:
    y,arr=data(series)
    med=np.nanmedian(arr,axis=0)
    print('n comparison',np.sum(np.isfinite(arr),axis=0).min(),np.sum(np.isfinite(arr),axis=0).max())
    res=y-med
    res[np.sum(np.isfinite(arr),axis=0)<4]=np.nan
    night.extend([y,med,res])
    for name,vals in [('target',y),('differential',res)]:
        for slope in [False,True]:
            for delta in [-uncertainty(n)/60,0,uncertainty(n)/60]:
                row=[series,name,int(slope),delta,*test(vals,delta,slope)]
                summary.append(row)
                if delta==0:print(row)
    print('comparison fits', [round(float(test(v-np.nanmedian(np.delete(arr,j,axis=0),axis=0))[0]),2) for j,v in enumerate(arr)])
    injection=test(res-3*template())[0]-test(res)[0]
    assert abs(injection-3)<1e-6
save('models.csv','flux,series,linear_trend,offset_hr,depth_ppt,cluster_se_ppt,scatter_ppt',summary)
save('night.csv','approx_bjd_tdb,dt_hr,template,TAM_ppt,TAM_control,TAM_differential,raw_ppt,raw_control,raw_differential',zip(*night))
