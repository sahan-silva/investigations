import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from model import *
from scipy.optimize import least_squares
R=6371.0; H=10.668
def gc(lat,lon,trk,d):
    la,lo,t=np.radians(lat),np.radians(lon),np.radians(trk); dd=d/R
    la2=np.arcsin(np.sin(la)*np.cos(dd)+np.cos(la)*np.sin(dd)*np.cos(t))
    lo2=lo+np.arctan2(np.sin(t)*np.sin(dd)*np.cos(la),np.cos(dd)-np.sin(la)*np.sin(la2))
    # track at new point
    y=np.sin(lo-lo2)*np.cos(la); x=np.cos(la2)*np.sin(la)-np.sin(la2)*np.cos(la)*np.cos(lo-lo2)
    t2=(np.degrees(np.arctan2(y,x))+180)%360
    return np.degrees(la2),np.degrees(lo2),t2
def rhumb(lat,lon,trk,d):
    la,lo,t=np.radians(lat),np.radians(lon),np.radians(trk); dd=d/R
    dla=dd*np.cos(t); la2=la+dla
    dpsi=np.log(np.tan(np.pi/4+la2/2)/np.tan(np.pi/4+la/2)); q=dla/dpsi if abs(dpsi)>1e-12 else np.cos(la)
    lo2=lo+dd*np.sin(t)/q
    return np.degrees(la2),np.degrees(lo2),trk
T0=T('19:41:02.906')
def resid(x,mode,use_bfo=True,fix_v=None):
    lat0,lon0,trk,v=x if fix_v is None else (*x,fix_v)
    r=[]
    for u,b,bf,st in obs:
        t=T(u); d=v*1.852*(t-T0)
        la,lo,tk=(gc if mode=='gc' else rhumb)(lat0,lon0,trk,d)
        p=geo2ecef(la,lo,H); ps,_=sat(t); rr=np.linalg.norm(ps-p)
        r.append((rr-rng(b,t))/ (9.3 if u.startswith('00:19') else 4.3+3))  # BTO sigma km (+model slack)
        if use_bfo and not u.startswith('00:19'):
            r.append((bfo(la,lo,H,v,tk,0,t,st)-bf)/7.0)
    return np.array(r)
def endpoint(x,mode):
    lat0,lon0,trk,v=x; t=T('00:19:29.416'); d=v*1.852*(t-T0)
    return (gc if mode=='gc' else rhumb)(lat0,lon0,trk,d)
out={}
for mode in ['gc','rhumb']:
    best=None
    for la0 in [-3,0,3]:
        for lo0 in [92,94,96]:
            for trk in [175,185,195]:
                for v in [440,480]:
                    s=least_squares(resid,[la0,lo0,trk,v],args=(mode,),bounds=([-15,85,120,300],[15,105,250,560]))
                    if best is None or s.cost<best.cost: best=s
    x=best.x; ep=endpoint(x,mode); r=resid(x,mode)
    print(mode,'start19:41',np.round(x[:2],2),'track',round(x[2],1),'GS kt',round(x[3],1),'chi2',round(2*best.cost,2),'end',np.round(ep[:2],2))
    print('  residuals (BTO,BFO pairs, in sigma):',np.round(r,2))
    out[mode]=dict(start=list(x[:2]),track=x[2],gs=x[3],chi2=2*best.cost,end=list(ep[:2]))
# Speed family: fix speed, fit others BTO+BFO, report endpoint & chi2
fam=[]
for mode in ['gc','rhumb']:
  for v in range(360,541,20):
    best=None
    for la0 in [-3,0,3]:
      for trk in [170,185,200]:
        s=least_squares(resid,[la0,94,trk],args=(mode,True,v),bounds=([-15,85,120],[15,105,250]))
        if best is None or s.cost<best.cost: best=s
    ep=endpoint([*best.x,v],mode)
    fam.append(dict(mode=mode,gs=v,chi2=round(2*best.cost,2),trk=round(best.x[2],1),end_lat=round(ep[0],2),end_lon=round(ep[1],2)))
    print(mode,v,round(2*best.cost,2),round(best.x[2],1),round(ep[0],2),round(ep[1],2))
out['family']=fam
json.dump(out,open('fit_out.json','w'),indent=1)
