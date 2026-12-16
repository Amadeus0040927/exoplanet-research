"""Local recheck of TIC 159737160. Run from the directory containing data/."""
from pathlib import Path
import csv, json, os
os.environ.setdefault('MPLCONFIGDIR',str(Path('.mpl').resolve()))
import numpy as np
from scipy.optimize import least_squares
from astropy.io import fits
from astropy import constants as const
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import binned_statistic

D=Path('data')
REF=3497.16
rng=np.random.default_rng(159737160)
def load(pattern):
    f,=D.glob(pattern)
    with fits.open(f) as h:
        assert h[0].header['TICID']==159737160
        assert h[1].header['BJDREFI']==2457000
        return h[1].data.copy()

def spoc(s):
    return load(f'hlsp_tess-spoc*s00{s}*lc.fits')
def curve(d,field):
    t,y=d['TIME'].astype(float),d[field].astype(float)
    ok=np.isfinite(t+y)
    if 'QUALITY' in d.names:
        ok &= d['QUALITY']==0
    return t[ok],y[ok]

def model(x,p,cadence=200):
    # Hours, ppm. Integrate the trapezoid over a 200-second cadence.
    mid,depth,total,ramp,c0,c1,c2=p
    z=abs(x[:,None]+np.arange(-3,4)*(cadence/3600/7)-mid)
    loss=np.clip((total/2-z)/ramp,0,1).mean(axis=1)
    return c0+c1*x+c2*x*x-depth*loss
def fit(x,y,deg=2,guess=None,cadence=200):
    init=[0,3000,4.7,.4,0,0,0] if guess is None else guess
    def residual(p):
        return model(x,np.r_[p,0] if deg==1 else p,cadence)-y
    lim=4+deg+1
    result=least_squares(residual,init[:lim],bounds=([-1.5,0,2,.04,-2e4,-2e3,-200][:lim],
               [1.5,1e4,8,1.,2e4,2e3,200][:lim]),x_scale='jac',max_nfev=100)
    return np.r_[result.x,0] if deg==1 else result.x
def measure(d,f,hours=31.2,deg=2,ref=REF,cadence=200):
    t,a=curve(d,f)
    use=abs(t-ref)<hours/24
    x=(t[use]-ref)*24
    y=(a[use]/np.median(a[use])-1)*1e6
    # Clip gross outliers only outside the event.
    r=y-np.polyval(np.polyfit(x[abs(x)>4],y[abs(x)>4],deg),x)
    keep=(abs(x)<4)|(abs(r)<6*1.4826*np.median(abs(r)))
    x,y=x[keep],y[keep]
    p=fit(x,y,deg,cadence=cadence)
    return x,y,p
def block_errors(x,y,p,n=400):
    base=model(x,p)
    res=y-base
    # Circular moving-block residual bootstrap, 9 cadences per block.
    length=9
    ids=(rng.integers(len(x),size=(n,(len(x)+length-1)//length,1))+np.arange(length))%len(x)
    vals=np.array([fit(x,base+res[idx],guess=p)[:4] for idx in ids.reshape(n,-1)[:,:len(x)]])
    return np.std(vals,axis=0,ddof=1)

def windows(t0):
    # Test whether a predicted 4 h flat core would have quality-zero data.
    # Sample periods, not a posterior or detection probability.
    periods=np.arange(1000,200001)/1000
    rows=[]
    best=np.zeros_like(periods)
    for s in [25,26,40,52,53,79,80]:
        d=spoc(s)
        t,a=curve(d,'PDCSAP_FLUX')
        dt=np.median(np.diff(t))
        width=2/24
        # For each epoch number, only visit periods overlapping this sector.
        cov=np.zeros_like(periods)
        for sign in [-1,1]:
            low,high=sorted([sign*(t[0]-t0),sign*(t[-1]-t0)])
            for k in range(1,int(high+width)+1):
                i,j=np.searchsorted(periods,[(low-width)/k,(high+width)/k])
                if i>=j: continue
                center=t0+sign*k*periods[i:j]
                count=np.searchsorted(t,center+width)-np.searchsorted(t,center-width)
                cov[i:j]=np.maximum(cov[i:j],np.minimum(1,count*dt/(2*width)))
        best=np.maximum(best,cov)
        rows.append([s,len(d),len(t),round(dt*86400),t[0],t[-1],round(len(t)*dt,4)])
    with open('coverage.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['sector','rows','good_pdcsap','cadence_s','first_btjd','last_btjd','good_days_approx'])
        w.writerows(rows)
    print('coverage',rows)
    with open('period_windows.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['max_core_coverage_below','first_period_d','last_period_d','grid_count'])
        for threshold in [.01,.25,.5,.75]:
            ix=np.flatnonzero(best<threshold)
            groups=np.split(ix,np.where(np.diff(ix)>1)[0]+1)
            print(threshold,'first intervals',[(periods[g[0]].item(),periods[g[-1]].item()) for g in groups[:8]])
            for g in groups:
                w.writerow([threshold,periods[g[0]],periods[g[-1]],len(g)])
    return periods,best

if __name__=='__main__':
    d=spoc(80)
    q=load('hlsp_qlp*s0080*fits')
    a=load('hlsp_tars*s0080*fits')
    fitslist=[('SPOC PDCSAP',d,'PDCSAP_FLUX'),('SPOC SAP',d,'SAP_FLUX'),('QLP SAP',q,'SAP_FLUX'),('QLP DET',q,'DET_FLUX'),('TARS',a,'FLUX')]
    out=[]
    for label,ds,field in fitslist:
        for hours,deg in [(31.2,2),(31.2,1),(19.2,2),(43.2,2)]:
            x,y,p=measure(ds,field,hours,deg)
            out.append([label,hours,deg,len(x),REF+p[0]/24,p[1],p[2],p[3]])
    with open('fits.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['series','half_window_hr','degree','n','btjd','flat_depth_ppm','T14_hr','ramp_hr'])
        w.writerows(out)
    for row in out[::4]: print(row[:4],np.round(row[4:],6))
    x,y,p=measure(d,'PDCSAP_FLUX')
    err=block_errors(x,y,p)
    print('bootstrap errors',err,err[0]/24)
    t0=REF+p[0]/24
    star=json.loads((D/'exofop.json').read_text())['stellar_parameters'][1]
    radius=float(star['srad'])*.05376*(const.R_sun/const.R_earth).value
    print('Rp from original k',radius,radius*np.hypot(.00163/.05376,float(star['srad_e'])/float(star['srad'])))
    np.savetxt('event.csv',np.c_[REF+x/24,y-np.polyval(p[4:][::-1],x),model(x,p)-np.polyval(p[4:][::-1],x)],delimiter=',',header='btjd,pdcsap_detrended_ppm,trapezoid_ppm',comments='',fmt='%.8f')
    periods,best=windows(t0)
    np.savez(D/'analysis.npz',periods=periods,best=best,p=p,err=err,t0=t0)
