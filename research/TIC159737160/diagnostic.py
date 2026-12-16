from verify import *
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter
import hashlib

data=np.load(D/'analysis.npz')
t0=float(data['t0'])
p=data['p']
# Check the one's-complement sum of each entire raw HDU including padding.
with open('manifest.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['filename','bytes','sha256','verified_HDU_indices'])
    for path in sorted(D.rglob('*.fits')):
        raw=path.read_bytes()
        verified=[]
        with fits.open(path) as hd:
            for i,hdu in enumerate(hd):
                if 'CHECKSUM' not in hdu.header: continue
                info=hd.fileinfo(i)
                end=info['datLoc']+info['datSpan']
                val=int(np.frombuffer(raw[info['hdrLoc']:end],dtype='>u4').sum(dtype=np.uint64))
                while val>>32: val=(val&0xffffffff)+(val>>32)
                assert val==0xffffffff,(path,i)
                verified.append(i)
        w.writerow([path.relative_to(D).as_posix(),len(raw),hashlib.sha256(raw).hexdigest(),str(verified)])
path,=D.glob('*s0080*tp.fits')
with fits.open(path) as hd:
    assert hd[0].header['TICID']==159737160 and hd[0].header['SECTOR']==80
    d=hd[1].data
    dt=(d['TIME']-t0)*24
    flux=d['FLUX'].astype(float)
    good=(d['QUALITY']==0)&np.all(np.isfinite(flux),axis=(1,2))
    inside=good&(abs(dt)<1.8)
    outside=good&(abs(dt)>3.2)&(abs(dt)<7.2)
    wcs=WCS(hd[2].header)
    bkg=d['FLUX_BKG'].astype(float)
    print('images',inside.sum(),outside.sum(),'background differential',np.median(bkg[inside].mean(0)-bkg[outside].mean(0)))
Y,X=np.indices(flux.shape[1:])
region=(abs(X-5)<=2)&(abs(Y-5)<=2)
def loc(img):
    def res(v):
        x,y,a,s,b=v
        return (img-b-a*np.exp(-((X-x)**2+(Y-y)**2)/(2*s*s)))[region]
    return least_squares(res,[5,5,img[5,5],.8,0],bounds=([3,3,0,.25,-np.inf],[7,7,np.inf,2,np.inf])).x[:2]
oot=flux[outside].mean(0)
diff=oot-flux[inside].mean(0)
star=loc(oot)
center=loc(diff)
delta=center-star
print('star, diff, offset',star,center,np.linalg.norm(delta))
def sample(cube):
    ix=rng.integers(len(cube),size=((len(cube)+8)//9,1))
    return cube[((ix+np.arange(9))%len(cube)).ravel()[:len(cube)]].mean(0)
rel=[]
for _ in range(250):
    ref=sample(flux[outside])
    rel.append(loc(ref-sample(flux[inside]))-loc(ref))
print('coord scatter',np.std(rel,axis=0),'r95 about fit',np.percentile(np.linalg.norm(rel-delta,axis=1),95))
gaia=list(csv.DictReader((D/'gaia.csv').open()))
def pos(r):
    ra,dec=map(float,(r['ra'],r['dec']))
    # Gaia DR3 reference epoch 2016.0 to approx. mid 2024.
    return np.array(wcs.all_world2pix(ra+float(r['pmra'] or 0)*8.25/3.6e6/np.cos(np.deg2rad(dec)),dec+float(r['pmdec'] or 0)*8.25/3.6e6,0))
assert gaia[0]['source_id']=='4609130134930472320'
offsets=np.array([pos(row)-pos(gaia[0]) for row in gaia])
near=1+np.argmin(np.linalg.norm(offsets[1:],axis=1))
comp=star+offsets[near]
print('nearest',gaia[near]['source_id'],gaia[near]['phot_g_mean_mag'],comp,np.linalg.norm(offsets[near])*21)
np.savetxt('difference.csv',diff,delimiter=',',fmt='%.6f')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#385269','text.color':'#102e49','xtick.color':'#385269','ytick.color':'#385269','axes.edgecolor':'#b0bdc8'})
fig=plt.figure(figsize=(11,8.7),facecolor='white')
fig.text(.075,.946,'TIC 159737160   /   A single dimming in TESS Sector 80',fontsize=19,weight='bold')
fig.text(.075,.91,'Camera 3   •   CCD 1   •   200 s cadence   /   Candidate under review   /   No measured period',color='#52687a',fontsize=11)
ax=fig.add_axes([.08,.565,.56,.27])
ax.set_title('A    Light curve and trapezoid fit',loc='left',weight='bold',pad=12)
e=np.genfromtxt('event.csv',delimiter=',',names=True)
x=(e['btjd']-t0)*24
y=e['pdcsap_detrended_ppm']/1000
ax.scatter(x,y,s=7,color='#adbfcd',alpha=.7,label='PDCSAP')
edges=np.arange(-10,10.1,.5)
ax.scatter(edges[:-1]+.25,binned_statistic(x,y,bins=edges).statistic,s=16,color='#123c5e',label='30 min means',zorder=4)
ax.plot(x,e['trapezoid_ppm']/1000,color='#d65530',lw=2.2,label='Fit')
ax.set(xlim=(-9,9),ylim=(-7.5,5.5),xlabel='Hours from BJD (TDB) %.5f'%(t0+2457000),ylabel='Relative flux  (ppt)')
ax.legend(loc='lower center',ncol=3,frameon=False,fontsize=9)
b=fig.add_axes([.712,.565,.24,.27])
b.set_title('B    Missing light',loc='left',weight='bold',pad=12)
b.imshow(diff,origin='lower',cmap='magma',interpolation='nearest')
b.scatter(*star,marker='+',s=165,color='#16f5fc',lw=1.7)
b.scatter(*center,marker='o',s=240,facecolors='none',edgecolors='white',lw=1.5)
b.scatter(*comp,marker='x',s=65,color='#a1fa8c',lw=1.6)
b.set(xlim=(1.5,8.5),ylim=(1.5,8.5),xticks=range(2,9),yticks=range(2,9),xlabel='Column (pixel)',ylabel='Row')
fig.text(.704,.478,'+  Star      ○  Difference      ×  Neighbor',fontsize=9)
c=fig.add_axes([.08,.202,.86,.19])
c.set_title('C    How much of a repeat event could TESS have seen?',loc='left',weight='bold',pad=13)
period=data['periods']
cov=data['best']
c.fill_between(period,0,cov,step='mid',lw=0,color='#27827f')
c.set(xlim=(40,200),ylim=(0,1.04),yticks=[0,.5,1],yticklabels=['0%','50%','100%'],xlabel='Trial period (days)',ylabel='Best coverage')
fig.text(.08,.088,'Each trial uses the best-sampled 4 h core of a predicted repeat in S25, 26, 40, 52, 53, 79 or 80. Gaps leave periods untested.',fontsize=10)
fig.text(.08,.06,'Coverage alone cannot exclude a period. Panel B shows mean out-of-event minus in-event flux. The fit assumes a quadratic baseline.',fontsize=9,color='#52687a')
fig.text(.08,.026,'Source   MAST TESS-SPOC   /   Gaia DR3   •   Reanalysis 2026-12-16   •   TIC 159737160',fontsize=9,color='#52687a')
fig.savefig('TIC159737160.png',dpi=180)
fig.savefig(D/'preview.png',dpi=88)
