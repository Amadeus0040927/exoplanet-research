"""Screen for another similar 4-hour dip with two local baselines."""
from verify import *
t0=float(np.load(D/'analysis.npz')['t0'])
rows=[]
for s in [25,26,40,52,53,79,80]:
    t,y=curve(spoc(s),'PDCSAP_FLUX')
    dt=np.median(np.diff(t))*24
    x=(t-t[0])*24
    def window(l,r):
        a,b=np.searchsorted(x,[x+l,x+r])
        n=b-a
        def avg(v):
            sums=np.r_[0,np.cumsum(v)]
            return (sums[b]-sums[a])/np.maximum(n,1)
        return n*dt/(r-l),avg(y),avg(x)
    lc,l,lx=window(-8,-3)
    rc,r,rx=window(3,8)
    ic,v,vx=window(-2,2)
    bg=l+(r-l)*(vx-lx)/np.maximum(rx-lx,.01)
    depth=1e6*(1-v/np.maximum(bg,1e-6))
    ok=(ic>=.75)&(lc>=.7)&(rc>=.7)
    for field,idx in [('test',ok&(abs(t-t0)>.5)),('reference',ok&(abs(t-t0)<.1))]:
        if not idx.any(): continue
        j=np.argmax(np.where(idx,depth,-np.inf))
        rows.append([s,field,idx.sum(),t[j],depth[j],np.sum(idx&(depth>=2500))])
        print(s,field,round(t[j],5),round(depth[j]),int(rows[-1][-1]))
with open('repeat.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['sector','region','tested_centers','strongest_center_btjd','largest_mean_depth_ppm','centers_at_least_2500ppm'])
    w.writerows(rows)
