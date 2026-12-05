import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fit.py')).read().split('out={}')[0]; exec(src)
import numpy as np
LON0,LON1,LAT0,LAT1=84,118,-42,10
W,Hh=680,1000
def P(lon,lat): return ((lon-LON0)/(LON1-LON0)*W, (LAT1-lat)/(LAT1-LAT0)*Hh)
def pts(L): return ' '.join(f'{P(a,b)[0]:.1f},{P(a,b)[1]:.1f}' for a,b in L)
def arc(t,r,latmin,latmax):
    out=[]
    for la in np.arange(latmin,latmax,0.25):
        lons=np.linspace(80,120,801); d=[np.linalg.norm(sat(t)[0]-geo2ecef(la,lo,10.668))-r for lo in lons]
        d=np.array(d); idx=np.where(np.sign(d[:-1])!=np.sign(d[1:]))[0]
        if len(idx): i=idx[0]; lo=lons[i]-d[i]*(lons[i+1]-lons[i])/(d[i+1]-d[i]); out.append((lo,la))
    return out
arcs={}
for u,b,_,_ in obs:
    t=T(u); arcs[u]=arc(t,rng(b,t),-42,10)
svg=[]
# grid
for lo in range(85,119,5):
    x,_=P(lo,0); svg.append(f'<line class="g" x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{Hh}"/><text class="gl" x="{x+3:.1f}" y="{Hh-6}">{lo}°E</text>')
for la in range(-40,11,5):
    _,y=P(0,la); svg.append(f'<line class="g" x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}"/><text class="gl" x="4" y="{y-4:.1f}">{abs(la)}°{"S" if la<0 else ("N" if la>0 else "")}</text>')
land=[[(95.3,5.6),(97.5,5.2),(100.3,2.5),(103.8,-1.0),(106.0,-3.0),(105.8,-5.9),(104.5,-5.9),(102.3,-4.0),(100.4,-1.0),(98.7,1.7),(96.0,3.8)],
 [(98.3,8.0),(100.2,6.5),(100.4,5.0),(101.3,2.8),(103.4,1.3),(104.2,1.4),(103.4,4.0),(102.3,6.2),(101.0,6.9),(100.3,8.5),(99.8,10),(99.2,10),(98.6,9.0)],
 [(98.4,10),(98.3,8.0),(98.6,9.0),(99.2,10)],
 [(105.2,-6.8),(106.5,-6.0),(108.3,-6.3),(110.5,-6.9),(112.6,-6.9),(114.5,-7.7),(114.4,-8.7),(111,-8.3),(108,-7.8),(106,-7.4)],
 [(118,-20.3),(116.7,-20.6),(114.2,-21.8),(113.4,-23.6),(113.4,-26.0),(114.1,-27.7),(114.9,-29.2),(115.0,-30.5),(115.7,-31.9),(115.7,-33.4),(115.0,-33.6),(115.0,-34.3),(116.0,-35.0),(118,-35.0)],
 [(104.0,10),(105.0,8.6),(106.8,9.5),(107.5,10)],[(117.5,7),(116,6),(115.3,5),(117.5,4.2),(118,4.5),(118,7)]]
for L in land: svg.append(f'<polygon class="land" points="{pts(L)}"/>')
# search bands on arc 7
a7=arcs['00:19:29.416']
def seg(a,b): return [p for p in a7 if a<=p[1]<=b]
bands=[('s1',-39.5,-33.0,-0.9),('s2',-35.6,-25.0,0.0),('s3',-36.0,-33.0,0.9)]
for cls,a,b,off in bands:
    svg.append(f'<polyline class="{cls}" points="{pts([(lo+off,la) for lo,la in seg(a,b)])}"/>')
# arcs
for u,L in arcs.items():
    cls='a7' if u.startswith('00:19') else 'arc'
    svg.append(f'<polyline class="{cls}" points="{pts(L)}"/>')
# arc labels near lat -2 .. using lon at given lat
for u,lab in [('20:41:04.904','19:41 / 20:41'),('21:41:26.905','21:41'),('22:41:21.906','22:41'),('00:10:59.928','00:11'),('00:19:29.416','00:19 = 7th arc')]:
    L=arcs[u]; tl={'20:41:04.904':-17.0,'21:41:26.905':-21.0,'22:41:21.906':-17.0,'00:10:59.928':-17.0,'00:19:29.416':-12.0}[u]; p=[q for q in L if abs(q[1]-tl)<0.2]
    if not p: p=[L[0]]
    x,y=P(*p[0]); svg.append(f'<text class="al" x="{x+4:.1f}" y="{y:.1f}">{lab}</text>')
# early path
early=[(101.71,2.75),(103.59,6.94),(102.3,6.4),(100.3,5.6),(98.7,6.3),(96.35,6.57)]
svg.append(f'<polyline class="early" points="{pts(early)}"/>')
# unknown leg
x=[0.68,93.64,182.7,475.0]
svg.append(f'<polyline class="unk" points="{pts([(96.35,6.57),(95.0,5.0),(x[1],x[0])])}"/>')
fp=[]
for k in range(0,101):
    t=T0+(T('00:19:29.416')-T0)*k/100; la,lo,_=gc(x[0],x[1],x[2],x[3]*1.852*(t-T0)); fp.append((lo,la))
svg.append(f'<polyline class="fit" points="{pts(fp)}"/>')
# endpoint band 32.4-37.3 on arc 7
svg.append(f'<polyline class="band" points="{pts(seg(-37.3,-32.4))}"/>')
marks=[(101.71,2.75,'KLIA','r'),(103.59,6.94,'IGARI 17:20','r'),(100.3,5.4,'Penang','l'),(96.35,6.57,'Last radar 18:22','l'),
 (105.6,-10.5,'Christmas I.','r'),(96.8,-12.2,'Cocos Is.','r'),(96.5,-32.5,'Broken Ridge','r'),(99.93,-29.13,'WSPR (Godfrey 2024)','r'),
 (93.79,-34.23,'UGIB 2020','r'),(92.8,-35.6,'CSIRO drift','b'),(115.86,-31.95,'Perth','l')]
for lo,la,lab,side in marks:
    X,Y=P(lo,la); tx=X+7 if side=='r' else X-7; anc='start' if side=='r' else 'end'
    if side=='b': tx,anc,Y2=X-6,'end',Y+18
    else: Y2=Y+4
    svg.append(f'<circle class="pt" cx="{X:.1f}" cy="{Y:.1f}" r="3.5"/><text class="pl" x="{tx:.1f}" y="{Y2:.1f}" text-anchor="{anc}">{lab}</text>')
X,Y=P(93.21,-34.73); svg.append(f'<circle class="me" cx="{X:.1f}" cy="{Y:.1f}" r="7"/><text class="ml" x="{X-12:.1f}" y="{Y-8:.1f}" text-anchor="end">My best fit</text><text class="ml" x="{X-12:.1f}" y="{Y+8:.1f}" text-anchor="end">34.7°S 93.2°E</text>')
open('map.svg','w').write(f'<svg viewBox="0 0 {W} {Hh}" role="img" aria-label="Map of MH370 satellite arcs, fitted path and search areas">'+''.join(svg)+'</svg>')
print(len(''.join(svg)))
