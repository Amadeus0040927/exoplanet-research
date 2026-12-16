"""Check integer cycle counts connecting S52 and S80 independently of S40."""
from verify import *
with open('events.csv') as f:
    events={int(r['sector']):float(r['btjd']) for r in csv.DictReader(f) if r['series']=='PDCSAP'}
series={s:curve(spoc(s),'PDCSAP_FLUX') for s in (25,26,40,52,53,79,80)}
t0=events[80]
gap=t0-events[52]
out=[]
for k in range(1,31):
    per=gap/k
    r40=(events[40]-t0+round((t0-events[40])/per)*per)
    extra=[]
    for s,(t,y) in series.items():
        dt=np.median(np.diff(t))*24
        for n in range(1,int((t0-t[0]+.1)/per)+1):
            c=t0-n*per
            if min(abs(np.array(list(events.values()))-c))<.12 or c<t[0]-.1 or c>t[-1]+.1:continue
            x=(t-c)*24
            a=abs(x)<2
            b=(abs(x)>3)&(abs(x)<8)
            if a.sum()*dt<3 or min(sum(b&(x<0)),sum(b&(x>0)))*dt<3.5:continue
            depth=1e6*(1-np.mean(y[a]/np.polyval(np.polyfit(x[b],y[b],1),x[a])))
            extra.append((s,c,round(depth)))
    row=[k,per,r40,len(extra),max([v[2] for v in extra],default=None),str(extra)]
    out.append(row)
    if k<=14 or not extra: print(k,round(per,5),round(r40,5),len(extra),row[4],extra[:1])
with open('aliases.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['cycles_S52_S80','period_d','S40_O_minus_C_d','extra_testable_centers','max_extra_depth_ppm','extra_sector_btjd_ppm'])
    w.writerows(out)
