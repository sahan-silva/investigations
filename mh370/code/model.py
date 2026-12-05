import numpy as np, json, sys
c=299792.458
a=6378.137; f=1/298.257223563; e2=f*(2-f)
def geo2ecef(lat,lon,h):
    la,lo=np.radians(lat),np.radians(lon); N=a/np.sqrt(1-e2*np.sin(la)**2)
    return np.array([(N+h)*np.cos(la)*np.cos(lo),(N+h)*np.cos(la)*np.sin(lo),(N*(1-e2)+h)*np.sin(la)])
def enu(lat,lon):
    la,lo=np.radians(lat),np.radians(lon)
    E=np.array([-np.sin(lo),np.cos(lo),0]); N=np.array([-np.sin(la)*np.cos(lo),-np.sin(la)*np.sin(lo),np.cos(la)]); U=np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
    return E,N,U
# ephemeris (ATSB Table 3), times in hours since 16:00
eph=np.array([[0.5,18122.9,38080.0,828.5,.00216,-.00107,.06390],[0.75,18124.8,38079.0,884.2,.00212,-.00114,.05980],[0.9167,18126.1,38078.3,919.2,.00209,-.00118,.05693],[1.0833,18127.3,38077.6,952.5,.00206,-.00120,.05395],[2.4167,18136.7,38071.8,1148.5,.00188,-.00117,.02690],[3.6667,18145.1,38067.0,1206.3,.00189,-.00092,-.00148],[4.6667,18152.1,38064.0,1159.7,.00200,-.00077,-.02422],[5.6667,18159.5,38061.3,1033.8,.00212,-.00076,-.04531],[6.6667,18167.2,38058.3,837.2,.00211,-.00096,-.06331],[8.1667,18177.5,38051.7,440.0,.00160,-.00151,-.08188],[8.3333,18178.4,38050.8,390.5,.00150,-.00158,-.08321]])
def sat(t):
    # Hermite-ish: linear interp of pos with velocity correction via cubic hermite
    i=np.searchsorted(eph[:,0],t)-1; i=min(max(i,0),len(eph)-2)
    t0,t1=eph[i,0],eph[i+1,0]; h=(t1-t0)*3600; s=(t-t0)/(t1-t0)
    p0,p1=eph[i,1:4],eph[i+1,1:4]; v0,v1=eph[i,4:7],eph[i+1,4:7]
    h00=2*s**3-3*s**2+1;h10=s**3-2*s**2+s;h01=-2*s**3+3*s**2;h11=s**3-s**2
    p=h00*p0+h10*h*v0+h01*p1+h11*h*v1
    v=v0+(v1-v0)*s
    return p,v
perth=np.array([-2368.8,4881.1,-3342.0])
BIAS=-495679
fu,fd=1646.6525e6,3615.1525e6
def T(hms):
    h,m,s=[float(x) for x in hms.split(':')]; return (h+24 if h<12 else h)-16+m/60+s/3600
obs=[ # utc, BTO corrected, BFO, sat+AFC term
 ('19:41:02.906',11500,111,-0.5),('20:41:04.904',11740,141,-1.5),('21:41:26.905',12780,168,-18.0),('22:41:21.906',14540,204,-28.5),('00:10:59.928',18040,252,-37.7),('00:19:29.416',18400,182,-37.8)]
def rng(bto,t):
    ps,_=sat(t); return c*(bto-BIAS)*1e-6/2-np.linalg.norm(ps-perth)
nom=geo2ecef(0,64.5,35788.12+422)  # DSTG compensation satellite (approx, spherical-ish)
def bfo(lat,lon,h,gs_kt,trk,vs_fpm,t,sterm,bias=150.0):
    p=geo2ecef(lat,lon,h); E,N,U=enu(lat,lon)
    gs=gs_kt*1.852/3600; v=gs*(np.sin(np.radians(trk))*E+np.cos(np.radians(trk))*N)+vs_fpm*0.3048/60/1000*U
    ps,vs=sat(t)
    los=(ps-p)/np.linalg.norm(ps-p)
    up=fu/c*np.dot(v-vs,los)          # approaching -> positive
    p0=geo2ecef(lat,lon,0); los_n=(nom-p0)/np.linalg.norm(nom-p0)
    vh=gs*(np.sin(np.radians(trk))*E+np.cos(np.radians(trk))*N)
    comp=-fu/c*np.dot(vh,los_n)
    losd=(perth-ps)/np.linalg.norm(perth-ps)
    down=fd/c*np.dot(vs,losd)
    return up+comp+down+sterm+bias
