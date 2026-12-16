"""Cross-check three events. Epoch counts test a hypothesis, not a measured period."""
from verify import *
from astropy.wcs import WCS
from scipy.stats import binned_statistic
cases=[(40,2397.40913,-10),(52,2727.32554,-7),(80,3497.15710,0)]
fig,axes=plt.subplots(3,3,figsize=(12,8.8),gridspec_kw={'width_ratios':[2,1.4,1]})
fig.subplots_adjust(left=.085,right=.98,bottom=.15,top=.81,hspace=.42,wspace=.32)
fig.text(.08,.932,'TIC 159737160   /   Three dips to compare',fontsize=21,weight='bold',color='#17354a')
fig.text(.08,.888,'The timing suggests a 109.97-day trial period. Sector 40 has background and quality flags that complicate interpretation.',fontsize=10)
rows=[]
controls=[]
times=[]
def depth(d,field,time):
    t,y=curve(d,field)
    u=(t-time)*24
    a=abs(u)<2
    b=(abs(u)>3)&(abs(u)<8)
    if a.sum()<5 or min(np.sum(b&(u<0)),np.sum(b&(u>0)))<4:return np.nan
    return 1e6*(1-(y[a]/np.polyval(np.polyfit(u[b],y[b],1),u[a])).mean())
def psf(img,x0,y0):
    Y,X=np.indices(img.shape)
    mask=(abs(X-round(x0))<=2)&(abs(Y-round(y0))<=2)
    def res(v):
        x,y,a,s,b=v
        return (img-b-a*np.exp(-((X-x)**2+(Y-y)**2)/(2*s*s)))[mask]
    return least_squares(res,[x0,y0,img[mask].max()-img[mask].min(),.8,np.median(img)],bounds=([x0-2,y0-2,0,.25,-np.inf],[x0+2,y0+2,np.inf,2,np.inf])).x[:2]
for j,(s,time,epoch) in enumerate(cases):
    cad=600 if s!=80 else 200
    d=spoc(s)
    print('Sector',s)
    q=load(f'hlsp_qlp*s00{s}*fits')
    a=load(f'hlsp_tars*s00{s}*fits')
    for name,ds,field in [('PDCSAP',d,'PDCSAP_FLUX'),('SAP',d,'SAP_FLUX'),('QLP SAP',q,'SAP_FLUX'),('TARS',a,'FLUX')]:
        x,y,p=measure(ds,field,31.2,2,time,cad)
        base=model(x,p,cad)
        res=y-base
        size=1800//cad
        ids=(rng.integers(len(x),size=(160,(len(x)+size-1)//size,1))+np.arange(size))%len(x)
        if name=='PDCSAP':
            vals=np.array([fit(x,base+res[idx],guess=p,cadence=cad)[:3] for idx in ids.reshape(len(ids),-1)[:,:len(x)]])
            err=np.std(vals,axis=0,ddof=1)
            err[0]/=24
            times.append([epoch,time+p[0]/24,err[0]])
            ax=axes[j,0]
            flux=(y-np.polyval(p[4:][::-1],x))/1e3
            ax.scatter(x,flux,s=6,color='#bccad4')
            edges=np.arange(-8,8.1,.5)
            ax.scatter(edges[:-1]+.25,binned_statistic(x,flux,bins=edges).statistic,s=13,color='#183e5f',zorder=4)
            ax.plot(x,(base-np.polyval(p[4:][::-1],x))/1e3,color='#d85432',lw=2)
            ax.set(xlim=(-8,8),ylim=(-6,4),ylabel=f'S{s}   /   Flux (ppt)')
            ax.text(.04,.05,f'BTJD {time+p[0]/24:.4f}',transform=ax.transAxes,fontsize=9)
        else:err=[np.nan]*3
        values=[s,name,time+p[0]/24,p[1],p[2],*err,depth(ds,field,time)]
        rows.append(values)
        print(name,np.round(values[2:],5))
    path,=D.glob(f'*s00{s}*tp.fits')
    with fits.open(path) as hd:
        assert hd[0].header['TICID']==159737160
        pix=hd[1].data
        u=24*(pix['TIME']-time)
        cube=pix['FLUX'].astype(float)
        ok=(pix['QUALITY']==0)&np.all(np.isfinite(cube),axis=(1,2))
        inside=ok&(abs(u)<1.8)
        outside=ok&(abs(u)>3.2)&(abs(u)<7.2)
        oot=cube[outside].mean(0)
        diff=oot-cube[inside].mean(0)
        pos=np.array(WCS(hd[2].header).all_world2pix(268.105,37.57279,0))
        star=psf(oot,*pos)
        dip=psf(diff,*star)
        print('xy',star,dip,'offset',np.linalg.norm(star-dip),'peak',np.unravel_index(np.argmax(diff),diff.shape))
        im=axes[j,2]
        im.imshow(diff,origin='lower',cmap='magma',interpolation='nearest')
        im.scatter(*star,marker='+',color='cyan',s=160,lw=2)
        im.scatter(*dip,facecolors='none',edgecolors='white',s=230,lw=1.4)
        im.set(xticks=[],yticks=[])
        for f in sorted((D/'controls').glob(f'*s00{s}*lc.fits')):
            with fits.open(f) as h:
                if any(h[0].header[k]!=hd[0].header[k] for k in ['CAMERA','CCD']):continue
                ctrl=h[1].data
                controls.append([s,h[0].header['TICID'],depth(ctrl,'SAP_FLUX',time),depth(ctrl,'PDCSAP_FLUX',time)])
    cs=np.array([r[2:] for r in controls if r[0]==s])
    print('control',len(cs),np.nanpercentile(cs,[25,50,75],axis=0))
    bx=axes[j,1]
    xx=(d['TIME']-time)*24
    m=(abs(xx)<8)
    bkg=d['SAP_BKG']-np.nanmedian(d['SAP_BKG'][m])
    bx.plot(xx[m],bkg[m],color='#187d79')
    bad=m&(d['QUALITY']!=0)
    for xt in xx[bad]:
        bx.axvline(xt,color='#d85432',alpha=.7,lw=1,zorder=5)
    bx.axvspan(-2,2,color='#a1c7ce',alpha=.3)
    bx.set(xlim=(-8,8),ylabel='e⁻ / s')
    for ax in axes[j,:2]:
        ax.spines[['top','right']].set_visible(False)
        ax.set_xticks([-8,-4,0,4,8])
        ax.tick_params(labelsize=9)
for ax,title in zip(axes[0],['TESS-SPOC PDCSAP','Background change','Missing light']):
    ax.set_title(title,pad=10,weight='bold',color='#17354a')
for ax in axes[2,:2]:ax.set_xlabel('Hours from search center')
fig.text(.08,.058,'Orange vertical lines mark flagged cadences. Images use separate scales. The cross marks the star and the circle marks the fitted loss of light.',fontsize=9)
fig.text(.08,.028,'MAST TESS-SPOC   /   2026-12-16     •     Exploratory analysis. Period aliases and unresolved sources remain possible.',fontsize=9,color='#415c74')
fig.savefig('comparison.png',dpi=175)
fig.savefig(D/'comparison_small.png',dpi=82)
for file,head,body in [('events.csv','sector,series,btjd,depth_ppm,T14_hr,btjd_error_d,depth_error_ppm,T14_error_hr,box_depth_ppm',rows),('controls.csv','sector,TIC,SAP_depth_ppm,PDCSAP_depth_ppm',controls)]:
    with open(file,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(head.split(','))
        w.writerows(body)
n,t,e=np.array(times).T
coef,cov=np.polyfit(n,t,1,w=1/e,cov='unscaled')
print('trial P, T0',coef,'formal errors',np.sqrt(np.diag(cov)),'residual minutes',(t-np.polyval(coef,n))*1440)
print('predict S40 from S52,S80', (t[0]-(t[2]-10*(t[2]-t[1])/7))*1440)
