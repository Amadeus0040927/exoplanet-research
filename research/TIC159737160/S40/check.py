"""TIC 159737160 Sector 40 follow-up. Run with Python 3.12 in the research environment."""
from pathlib import Path
import csv, io, zipfile, hashlib, os
import numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
from scipy.stats import binned_statistic
import warnings
OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
os.environ['MPLCONFIGDIR']=str(ROOT/'.mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
D=ROOT/'data'
rng=np.random.default_rng(40159737160)
def write(name,header,rows):
    with open(OUT/name,'w',newline='',encoding='utf-8') as file:
        w=csv.writer(file)
        w.writerow(header.split(','))
        w.writerows(rows)
def read(name):
    with open(ROOT/name,encoding='utf-8') as f:return list(csv.DictReader(f))
obs={int(r['sector']):r for r in read('events.csv') if r['series']=='PDCSAP'}
v52,v80=[float(obs[s]['btjd']) for s in [52,80]]
e52,e80=[float(obs[s]['btjd_error_d']) for s in [52,80]]
P=(v80-v52)/7
pred=v52-3*P
prediction_err=np.hypot(10*e52,3*e80)/7
duration=np.mean([float(obs[s]['T14_hr']) for s in [52,80]])
print('trial P, prediction BTJD, error min, duration hr',P,pred,prediction_err*1440,duration)
# Read primary data with exact cadence matching on spacecraft time.
hashes={r['filename']:r['sha256'] for r in read('manifest.csv')}
def saved(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==hashes[path.relative_to(D).as_posix()]
    return fits.open(path)
with zipfile.ZipFile(OUT/'tesscut.zip') as z:
    assert z.testzip() is None
    name,=z.namelist()
    with fits.open(io.BytesIO(z.read(name))) as hd:
        assert [hd[0].header[k] for k in ('SECTOR','CAMERA','CCD')]==[40,2,3]
        cut=hd[1].data.copy()
        org=np.array([hd[1].header[k] for k in ('1CRV5P','2CRV5P')])
with saved(next(D.glob('*s0040*tp.fits'))) as hd:
    pix=hd[1].data.copy()
    shift=np.array([hd[1].header[k] for k in ('1CRV5P','2CRV5P')])-org
    assert list(shift)==[4,4]
    aper=(hd[2].data&2)>0
with saved(next(D.glob('hlsp_tess-spoc*s0040*lc.fits'))) as hd:
    lc=hd[1].data.copy()
assert np.array_equal(pix['CADENCENO'],lc['CADENCENO'])
sc=pix['TIME']-pix['TIMECORR']
ct=cut['TIME']-cut['TIMECORR']
valid=np.flatnonzero(np.isfinite(sc))
ix=valid[np.searchsorted(sc[valid],ct-1e-6)]
assert len(np.unique(ix))==len(ct) and np.max(abs(sc[ix]-ct))<1e-7
t=pix['TIME'][ix]
x=24*(t-pred)
F=cut['FLUX'].astype(float)
X1,X2=pix['POS_CORR1'][ix].astype(float),pix['POS_CORR2'][ix].astype(float)
SAP=lc['SAP_FLUX'][ix].astype(float)
PDC=lc['PDCSAP_FLUX'][ix].astype(float)
flags=pix['QUALITY'][ix]|cut['QUALITY']|lc['QUALITY'][ix]
good=(flags==0)&np.isfinite(X1+X2+SAP+PDC)&np.isfinite(F).all(axis=(1,2))
print('cadences',len(t),good.sum(),'event',np.sum(abs(x)<duration/2),np.sum(good&(abs(x)<duration/2)))
print('flag hours',x[(flags!=0)&(abs(x)<10)])
Y,X=np.indices(F.shape[1:])
dx=X-8.54
dy=Y-8.87
dist=np.hypot(dx,dy)
# Select low-flux pixels once using the out-of-event median image.
sky0=F-np.median(F,axis=(1,2))[:,None,None]
ref=np.median(sky0[good&(abs(x)>6)],axis=0)
def subtract(quant,degree):
    sky=(dist>4)&(ref<np.percentile(ref,quant))
    A=np.stack([X*0+1,dx,dy,dx*dx,dx*dy,dy*dy],axis=-1)[:,:,:([1,3,6][degree])]
    coef=F[:,sky]@np.linalg.pinv(A[sky]).T
    return F-np.einsum('ik,abk->iab',coef,A),sky,coef[:,0]
cube,sky,bg=subtract(25,1)
print('sky count',sky.sum(),'range during +-8h',np.ptp(bg[abs(x)<8]))
masks={'r1.3':dist<=1.3,'r1.8':dist<=1.8,'r2.3':dist<=2.3,'r2.8':dist<=2.8}
masks['SPOC']=np.zeros_like(sky)
masks['SPOC'][4:15,4:15]=aper
# Control curves use the same CADENCENO. Median of fractional deviations after
# out-of-event normalization. Subtract with unit coefficient, no in-event training.
controls=[]
for file in sorted((D/'controls').glob('*s0040*lc.fits')):
    with saved(file) as hd:
        h=hd[0].header
        assert (h['CAMERA'],h['CCD'])==(2,3)
        d=hd[1].data
        assert np.array_equal(d['CADENCENO'],pix['CADENCENO'])
        y=d['SAP_FLUX'][ix].astype(float)
        y[d['QUALITY'][ix]!=0]=np.nan
        controls.append((h['TICID'],y))
assert len(controls)==12
def ppm(y):
    return 1e6*(y/np.nanmedian(y[good&(abs(x)<16)&(abs(x)>3)])-1)
C=np.array([ppm(y) for _,y in controls])
def med(C):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        return np.nanmedian(C,axis=0)
common=med(C)
good&=np.sum(np.isfinite(C),axis=0)>=9
def trap(u,total=duration,ramp=.5):
    offsets=(np.arange(15)-7)/90
    return np.mean(np.clip((total/2-abs(u[:,None]+offsets))/ramp,0,1),axis=1)
def nuisance(u,deg,xy=False,step=False,background=False):
    base=[np.ones(len(u)),u/12]
    if deg==2:base.append((u/12)**2)
    if xy:base.extend([100*(X1+.037),100*(X2-.025)])
    if step:base.append((u>3.8).astype(float))
    if background:base.append((bg-120)/20)
    return np.column_stack(base)
def solve(y,u=x,half=12,deg=2,xy=False,step=False,background=False,pre=False,boot=0):
    B=nuisance(u,deg,xy,step,background)
    h=trap(u)
    ok=good&np.isfinite(y)&(abs(u)<half)
    if pre:ok&=u<3.5
    M=np.column_stack((B,-h))[ok]
    pinv=np.linalg.pinv(M)
    a=pinv@y[ok]
    res=y[ok]-M@a
    err=np.nan
    if boot:
        # Wild cluster resampling keeps interruptions and local variance in place.
        g=np.floor(u[ok]).astype(int)
        g-=g.min()
        r=res/np.sqrt(1-np.sum(M*pinv.T,axis=1))
        shifts=rng.choice([-1,1],size=(boot,g.max()+1))[:,g]@(r*pinv[-1])
        err=np.std(shifts,ddof=1)
    return a[-1],err,y-B@a[:-1],ok
def free_fit(y,xy=True,step=True):
    B=nuisance(x,2,xy,step)
    ok=good&np.isfinite(y)&(abs(x)<12)
    A=B[ok]
    u=x[ok]
    def residual(p):
        v=y[ok]+p[0]*trap(u-p[1],p[2],p[3])
        return v-A@np.linalg.lstsq(A,v,rcond=None)[0]
    p=least_squares(residual,[3000,0,duration,.5],bounds=([0,-1,3,.1],[9000,1,7,1.4]),x_scale='jac').x
    return p
def depth(y,**kw):return solve(y,**kw)[0]
series={key:ppm(cube[:,m].sum(1)) for key,m in masks.items()}
target=series['SPOC']-common
print('apertures')
table=[]
for key,y in {**series,'SAP':ppm(SAP),'PDC':ppm(PDC),'controls':common}.items():
    a=solve(y,boot=2000)
    b=solve(y-common,boot=2000)
    c=solve(y-common,xy=True,step=True,boot=2000)
    row=[key,masks[key].sum() if key in masks else '',*a[:2],*b[:2],*c[:2]]
    table.append(row)
    print(key,np.round(row[2:]))
write('apertures.csv','series,pixels,direct_ppm,err,minus_controls_ppm,err_corr,minus_controls_motion_step_ppm,err_full',table)
print('free fits [depth,offset_hr,T14,ramp]')
for k,y in [('TESSCut',target),('PDCSAP',ppm(PDC)),('SAP',ppm(SAP)-common)]:
    print(k,free_fit(y),free_fit(y,False,False))
test=[]
for k,opts in [('primary',{}),('motion',dict(xy=True)),('step',dict(step=True)),('motion_step',dict(step=True,xy=True)),('pre_flag_linear',dict(pre=True,deg=1)),('pre_flag_quadratic',dict(pre=True)),('background_motion_step',dict(xy=True,background=True,step=True))]:
    a=solve(target,boot=5000,**opts)
    print(k, np.round(a[:2],1))
    test.append([k,*a[:2]])
for q in (15,25,35):
    for deg in (0,1,2):
        cube2,_,_=subtract(q,deg)
        test.append([f'sky_{q}_deg{deg}',*solve(ppm(cube2[:,masks['SPOC']].sum(1))-common,boot=1000)[:2]])
for h in (8,12,18,24):
    for deg in (1,2):
        test.append([f'half_{h}_deg{deg}',*solve(target,half=h,deg=deg,boot=1000)[:2]])
for j,(tic,_) in enumerate(controls):
    test.append([f'omit_{tic}',*solve(series['SPOC']-med(np.delete(C,j,axis=0)),boot=1000)[:2]])
write('sensitivity.csv','test,depth_ppm,cluster_se_ppm',test)
ctrl=[]
for j,(tic,_) in enumerate(controls):
    ctrl.append([tic,depth(C[j]),*solve(C[j]-med(np.delete(C,j,axis=0)),boot=2000)[:2]])
write('controls.csv','TIC,direct_ppm,leave_one_out_ppm,se_ppm',ctrl)
print('control LOO',np.round(np.array(ctrl)[:,2]))
# Empirical comparison elsewhere in this sector using the same linear estimator.
# Do not count the overlapping windows as independent tests.
def screen(c):
    u=(t-c)*24
    m=good&(abs(u)<12)
    if (m&(abs(u)<duration/2)).sum()<24 or min((m&(u< -3)).sum(),(m&(u>3)).sum())<36:return None
    A=np.column_stack([np.ones(m.sum()),u[m]/12,(u[m]/12)**2,-trap(u[m])])
    return np.linalg.lstsq(A,target[m],rcond=None)[0][-1]
trials=[]
for c in t[good&(abs(x)>15)]:
    val=screen(c)
    if val is not None:trials.append([c,val])
write('other_times.csv','BTJD,ppm',trials)
trial=np.array(trials)
print('trials N, max, quantiles',len(trial),trial[trial[:,1].argmax()],np.percentile(trial[:,1],[1,50,99]))
print('before next dump',screen(2412.09639-3.5886/24))
# Repeat with no use of post-flag samples for the local baseline.
def image_test(u=x,xy=True,step=True):
    idx=good&(abs(u)<12)
    design=np.column_stack((nuisance(u,2,xy,step),-trap(u)))[idx]
    W=np.linalg.pinv(design)
    coef=W@cube[idx].reshape(idx.sum(),-1)
    mean=coef[0].reshape(17,17)
    lost=coef[-1].reshape(17,17)-mean*(W[-1]@common[idx])/1e6
    return mean,lost
mean,lost=image_test()
def locate(img):
    s=dist<2.55
    def err(a):
        col,row,amp,b,sig=a
        return (img-amp*np.exp(-.5*((X-col)**2+(Y-row)**2)/sig**2)-b)[s]
    return least_squares(err,[8.54,8.87,np.max(img[s]),0,.8],
        bounds=([7,7,0,-np.inf,.35],[10,10.5,np.inf,np.inf,1.8])).x[:2]
cen=locate(mean)
print('image center/fit/offset',cen,locate(lost),np.linalg.norm(locate(lost)-cen))
print('loss',np.round(lost[6:12,6:12],2))
np.savetxt(OUT/'loss.csv',lost,delimiter=',',fmt='%.6f')
# Compare within-stamp field sources, using a local 1.8 px aperture on each.
small=[]
for label,cx,cy in [('target',8.54,8.87),('west',5.10,11.09),('south',9.31,5.55),('edge',11,3)]:
    ap=np.hypot(X-cx,Y-cy)<1.8
    y=ppm(cube[:,ap].sum(axis=1))
    small.append([label,cx,cy,*solve(y,boot=2000)[:2],*solve(y-common,xy=True,step=True,boot=2000)[:2]])
print('stamp',np.round(np.array([r[3:] for r in small])))
write('stamp.csv','region,x,y,direct_ppm,se_direct,controlled_ppm,se_controlled',small)
# Deliberately vary the scaling applied to the ensemble using only the off-event data.
for half in [12,24,36,48]:
    oot=good&(abs(x)>3)&(abs(x)<half)
    R=np.column_stack([nuisance(x,2,True,True),common])[oot]
    amp=np.linalg.lstsq(R,series['SPOC'][oot],rcond=None)[0][-1]
    print('control weighting',half,amp,depth(series['SPOC']-amp*common,xy=True,step=True))
# Compare exact template, variable duration and an unconstrained triangular event.
def shape_fit(y,kind):
    take=good&(abs(x)<12)
    u=x[take]
    B=nuisance(x,2,True,True)[take]
    W=np.linalg.pinv(B)
    def residual(p):
        if kind=='triangle':h=trap(u-p[1],p[2],p[2]/2)
        elif kind=='fixed':h=trap(u-p[1])
        else:h=trap(u-p[1],p[2],p[2]*p[3])
        r=y[take]+p[0]*h
        return r-B@(W@r)
    size={'triangle':3,'fixed':2,'free':4}[kind]
    res=least_squares(residual,[3000,0,4.7,.12][:size],bounds=([0,-1.5,2,.01][:size],[9000,1.5,9,.5][:size]),x_scale='jac')
    p=res.x
    T=duration if kind=='fixed' else p[2]
    ramp=.5 if kind=='fixed' else T*(.5 if kind=='triangle' else p[3])
    return [kind,p[0],p[1]*60,T,ramp,np.sqrt(np.mean(res.fun**2))]
shapes=[shape_fit(target,k) for k in ['fixed','free','triangle']]
print('shape',shapes)
write('shape.csv','shape,depth_ppm,offset_minutes,T14_hr,ramp_hr,residual_rms_ppm',shapes)
# Fixed-shape center scan and uncertainty, wild bootstrap on hourly clusters.
def timing(y):
    sel=good&(abs(x)<12)
    u=x[sel]
    B=nuisance(x,2,True,True)[sel]
    project=np.eye(len(u))-B@np.linalg.pinv(B)
    shifts=np.arange(-60,61,.5)
    H=np.stack([trap(u-d/60) for d in shifts])@project
    H/=np.linalg.norm(H,axis=1)[:,None]
    best=shifts[np.argmax(-H@y[sel])]
    A=np.column_stack((B,-trap(u-best/60)))
    fit=A@np.linalg.lstsq(A,y[sel],rcond=None)[0]
    cluster=np.floor(u).astype(int)+12
    synth=fit+(y[sel]-fit)*rng.choice([-1,1],size=(3000,24))[:,cluster]
    res=shifts[np.argmax(-H@synth.T,axis=0)]
    return best,np.std(res),np.percentile(res,[2.5,97.5])
print('timing',timing(target))
# A second check that does not require a fitted local time polynomial.
for a,b in [(2.5,3.5),(2.5,5.5),(3,8)]:
    l=good&(x>-b)&(x< -a)
    r=good&(x>a)&(x<b)
    core=good&(abs(x)<1.9)
    baseline=np.interp(x[core],[x[l].mean(),x[r].mean()],[target[l].mean(),target[r].mean()])
    print('flanks',a,b,l.sum(),r.sum(),np.mean(baseline-target[core]))
# How much does the difference-image center move when varying nuisance terms?
local=[]
for move,jump in [(False,False),(True,False),(False,True),(True,True)]:
    refim,im=image_test(x,move,jump)
    c1=locate(refim)
    c2=locate(im)
    local.append([move,jump,*c1,*c2,np.linalg.norm(c2-c1)])
write('centers.csv','xy_motion,step,star_x,star_y,dip_x,dip_y,offset_px',local)
print('locations',[round(float(r[-1]),3) for r in local])
# Compare like-for-like PDCSAP shapes. Use a quadratic plus a trapezoid in each 24h
# window. Integrate over the cadence. S40 center is referenced to the prediction.
def shape_compare():
    out=[]
    for s,c in [(40,pred),(52,v52),(80,v80)]:
        with saved(next(D.glob(f'hlsp_tess-spoc*s00{s}*lc.fits'))) as hd:
            d=hd[1].data
            xx=(d['TIME']-c)*24
            yy=d['PDCSAP_FLUX'].astype(float)
            A=(d['QUALITY']==0)&np.isfinite(yy)&(abs(xx)<12)
            u=xx[A]
            v=1e6*(yy[A]/np.median(yy[A])-1)
        B=np.column_stack((np.ones(len(u)),u/12,(u/12)**2))
        w=np.linalg.pinv(B)
        offsets=(np.arange(15)-7)/(90 if s!=80 else 270)
        def profile(p):
            return np.clip((p[2]/2-abs(u[:,None]-p[1]+offsets))/(p[2]*p[3]),0,1).mean(axis=1)
        def fun(p,y):
            yy=y+p[0]*profile(p)
            return yy-B@(w@yy)
        def fit_shape(y):
            return least_squares(fun,[2900,0,4.7,.12],args=(y,),x_scale='jac',
                       bounds=([0,-1.5,2,.01],[9000,1.5,9,.5])).x
        fit=fit_shape(v)
        rem=fun(fit,v)
        group=np.floor(u).astype(int)+12
        draws=np.array([fit_shape(v-rem+sign[group]*rem) for sign in rng.choice([-1,1],size=(180,24))])
        def values(p):return np.array([p[0],p[1]*60,p[2],p[2]*p[3],p[2]*(1-p[3])])
        out.append([s,*values(fit),*np.std([values(vv) for vv in draws],axis=0,ddof=1)])
        print('shape PDCSAP',s,np.round(out[-1][1:],3))
    write('shape_sectors.csv','sector,depth_ppm,offset_min,total_h,ramp_h,FWHM_h,se_depth,se_min,se_total,se_ramp,se_FWHM',out)
shape_compare()
# Withhold the full event and calibrate against spacecraft
# position, background and shared stellar signal on the flanks alone.
hold=[]
for half in (8,12,18,24):
    for usebg in (False,True):
        B=np.column_stack((nuisance(x,2,True,True,usebg),common/1000))
        train=good&(abs(x)>3)&(abs(x)<half)
        dep=series['SPOC']-B@np.linalg.lstsq(B[train],series['SPOC'][train],rcond=None)[0]
        core=good&(abs(x)<1.9)
        hold.append([half,usebg,-dep[core].mean(),np.std(dep[train]),bg[core].min(),bg[train].min()])
write('withheld.csv','half_hr,background_term,mean_core_loss_ppm,train_scatter_ppm,min_bg_event,min_bg_train',hold)
print('holdout',np.round([i[2] for i in hold]))
# Save cadence-level products and plot the corrected series.
full,err,y,sel=solve(target,xy=True,step=True,boot=5000)
direct=solve(series['SPOC'])[2]
cc=solve(common)[2]
simple=solve(target)
print('corrected',full,err)
times=np.flatnonzero(good&(abs(x)<12))
write('lightcurve.csv','btjd,hours_from_prediction,local_bg_e_s,raw_detrended_ppm,ensemble_detrended_ppm,corrected_ppm,model_ppm',zip(t[times],x[times],bg[times],direct[times],cc[times],y[times],-full*trap(x[times])))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9bb1bf','text.color':'#153247','axes.labelcolor':'#314f63','xtick.color':'#425f70','ytick.color':'#425f70'})
fig=plt.figure(figsize=(12,9))
fig.text(.078,.94,'TIC 159737160    /    Does the Sector 40 dip survive correction?',fontsize=19,weight='bold')
fig.text(.078,.9,f'Predicted center   BTJD {pred:.5f}     |     S52 to S80 in seven cycles     |     600 s exposures     |     Camera 2, CCD 3',fontsize=11,color='#45637a')
navy='#16415e'
teal='#007c77'
orange='#c9502b'
def decorate(ax):
    ax.axvspan(-duration/2,duration/2,color='#def2ed',alpha=.8,lw=0)
    ax.axvspan(3.505,4.172,color='#fee7da',lw=0)
    ax.axvline(0,color=teal,lw=.9,ls=':')
    ax.set_xlim(-8,8)
    ax.set_xticks(np.arange(-8,9,2))
ax=fig.add_axes([.085,.565,.525,.26]);decorate(ax)
ax.set_title('A    Re-extracted light curve',loc='left',pad=12,weight='bold')
ax.scatter(x[sel],y[sel]/1000,s=12,color='#91acbc',label='10 min')
edges=np.arange(-8,8.01,.5)
ax.scatter(edges[:-1]+.25,binned_statistic(x[sel],y[sel]/1000,bins=edges).statistic,s=24,color=navy,zorder=4,label='30 min')
xx=np.linspace(-8,8,800)
ax.plot(xx,-full*trap(xx)/1000,color=orange,lw=2.3,label='Fixed timing and shape')
ax.set(ylim=(-5.1,3.1),ylabel='Relative flux (ppt)')
ax.legend(frameon=False,ncol=3,fontsize=9,loc='upper left')
ax.tick_params(labelbottom=False)
b=fig.add_axes([.085,.387,.525,.15]);decorate(b)
b.plot(x[abs(x)<9],bg[abs(x)<9],color=navy,lw=1.6)
b.set(ylabel='Sky (e⁻/s/pixel)',xlabel='Hours from predicted center')
b.text(-7.8,np.min(bg[abs(x)<8])+1,'Local sky',color=navy)
b.text(4.35,np.max(bg[abs(x)<8])-2,'Flagged interval',color=orange,fontsize=9)
im=fig.add_axes([.675,.505,.31,.32])
im.set_title('B    Fitted missing light',loc='left',weight='bold',pad=12)
im.imshow(lost,origin='lower',cmap='magma',interpolation='nearest',vmin=-.5,vmax=3.7)
im.scatter(*cen,marker='+',color='cyan',lw=2,s=170)
im.scatter(*locate(lost),edgecolors='white',facecolors='none',lw=1.5,s=240)
im.scatter(9.076,8.01,marker='x',color='#8efa8b',lw=1.5,s=66)
im.set(xticks=range(5,13),yticks=range(5,13),xlim=(4.5,12.5),ylim=(4.5,12.5),xlabel='Column (pixel)',ylabel='Row')
fig.text(.692,.417,'+  Star     ○  Fitted dip     ×  Gaia neighbor',fontsize=10)
fig.text(.692,.383,'The centroid depends on the motion model.',fontsize=9,color='#45637a')
c=fig.add_axes([.085,.117,.87,.165])
c.set_title('C    Same template at other times in Sector 40',loc='left',weight='bold',pad=10)
c.plot(trial[:,0],trial[:,1]/1000,'.',ms=2,color=teal)
c.scatter(pred,simple[0]/1000,s=48,color=orange,zorder=4)
c.text(pred+.45,2.42,'Event   2.60 ppt',color=orange,fontsize=9,weight='bold')
c.axhline(0,color='#98afba',lw=.65)
c.set(xlim=(2390,2419),ylim=(-2.2,3.15),ylabel='Depth (ppt)',xlabel='BTJD')
fig.text(.085,.03,'A and B include motion and step terms. C uses a quadratic baseline plus the comparison stars. Overlapping trials are correlated.',fontsize=9,color='#45637a')
fig.savefig(OUT/'diagnostics.png',dpi=175)
fig.savefig(ROOT/'data'/'s40_preview.png',dpi=86)
