"""AHS paper. Independent Python 3.10+ geometry checks, standard library only."""
from math import isfinite,hypot,dist,atan2,pi,sin,cos,degrees,sqrt,isclose,fsum
import json, csv, sys, re
from pathlib import Path
from bisect import bisect_left
home=Path(__file__).resolve().parent
load=lambda n: json.loads((home/'inputs'/n).read_text(encoding='utf8'))
cfg=load('plan.json')
obs=load('observations.json')
tol=cfg['linear_mm']
def test(b,label):
 if not b: raise ValueError(label)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def rot(a):return (-a[1],a[0])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return hypot(*a)
def fracpath(path,n):
 test(n>=2 and len(path)>=2,'path or sample count')
 test(all(len(p)==2 and all(map(isfinite,p)) for p in path),'invalid coordinate')
 d=[0.]
 for a,b in zip(path,path[1:]):
  step=dist(a,b)
  test(step>0,'repeated vertex')
  d.append(d[-1]+step)
 for j in range(n):
  s=d[-1]*(j/(n-1))
  k=max(1,bisect_left(d,s))
  yield add(path[k-1],scale(sub(path[k],path[k-1]),(s-d[k-1])/(d[k]-d[k-1])))
def residual(a,b,n):
 return [dist(x,y) for x,y in zip(fracpath(a,n),fracpath(b,n))]
def check():
 out={'V1':[],'V2':{},'V3':[]}
 test([[x['r'],x['l']] for x in obs['chiral']]==cfg['r_half'],'inputs')
 for a in obs['chiral']:
  r,l=a['r'],a['l']
  if not r*l:
   test('rejected' in a,'zero dimension accepted')
   out['V1'].append(dict(r=r,l=l,rejected=True));continue
  D=2*hypot(l,r)
  periods=[(D,0),(D/2,D*sqrt(3)/2)]
  e=max(dist(p,q[:2]) for p,q in zip(periods,a['periods'],strict=True))
  theta=degrees(atan2(l,r))-30
  label=float(re.findall(r'= ([-0-9.]+)',a['formula'])[0])
  test(abs(theta-label)<=0.50001e-6,'rounded angle')
  err=[]
  for j,t in enumerate(periods+[sub(periods[1],periods[0])]):
   u=scale(t,1/D)
   # Inner tangent normal points below the direction to the next centre.
   pred=scale(sub(scale(u,r),scale(rot(u),l)),2*r/D)
   x,y,z=[a['nodes']['A'+str(k)][:2] for k in range(1+j*3,4+j*3)]
   g=sub(z,x)
   err.append([max(dist(x,pred),dist(y,scale(pred,-1)),dist(z,sub(t,pred))),
      max(abs(norm(x)-r),abs(dist(z,t)-r)),abs(norm(g)-2*l),
      max(abs(dot(x,g)),abs(dot(sub(z,t),g)))/(r*norm(g)),
      abs(degrees(atan2(dot(g,rot(u)),dot(g,u)))-(60-theta))])
  coord,radius,length,orth,angle=map(max,zip(*err))
  test(max(coord,radius,length,e)<=tol and orth<=cfg['orthogonality'] and angle<=cfg['degrees'],'V1 geometry')
  out['V1'].append(dict(r=r,l=l,D=D,theta=theta,coord=coord,radius=radius,length=length,orth=orth,angle=angle,period=e))
 P,Q=cfg['P'],cfg['Q']
 L=dist(P,Q)
 test(set(obs['edges'])=={'line','arc','cat','para','wave0','wave1'},'missing curve')
 for k,path in obs['edges'].items():
  test(len(path)==dict(line=2,arc=39,para=129,cat=129,wave0=129,wave1=97)[k],'edge count')
  test(all(len(pt)==2 and all(map(isfinite,pt)) for pt in path),'invalid edge')
  rec=dict(n=len(path),P=dist(P,path[0]),Q=dist(Q,path[-1]),poly_length=fsum(map(dist,path,path[1:])))
  test(max(rec['P'],rec['Q'])<=tol,k)
  if k.startswith('wave'):
   A,p,q=cfg['waves'][int(k[-1])]
   d=A*(sin(2*pi*q)-sin(2*pi*p))
   w=sqrt(L**2-d**2)
   u=scale(sub(Q,P),1/L)
   ux=scale(sub(scale(u,w),scale(rot(u),d)),1/L)
   def at(t):
    dy=A*(sin(2*pi*(p+(q-p)*t))-sin(2*pi*p))
    return add(P,add(scale(ux,w*t),scale(rot(ux),dy)))
   diff=max(dist(at(i/(len(path)-1)),a) for i,a in enumerate(path))
   test(diff<=tol,k+' interior')
   rec.update(wavelength=w/(q-p),tilt=degrees(atan2(-d,w)),vertex_error=diff)
  elif k!='line':
   rec.update(via=min(dist(a,cfg['via']) for a in path))
   test(rec['via']<=tol,k+' through point')
   if k=='arc':test(max(abs(dist(a,(15,0))-25) for a in path)<tol,'arc radius')
  out['V2'][k]=rec
 test([i for i,_ in obs['invalid']]==[2,3],'domain')
 out['V2_rejected']=[2,3]
 test(set(obs['seams'])=={'arcs','sine','array'},'missing seam')
 for name,pair in obs['seams'].items():
  a=pair['upper']
  b=[add(x,cfg['translation']) for x in reversed(pair['lower'])]
  test(pair['periods']==[[25,10],[0,20]],'period')
  test(len(a)==len(b)==(31 if name=='arcs' else 129),'seam sample count')
  for control in ([False,True] if name=='sine' else [False]):
   B=[b[0],b[-1]] if control else b
   for n in cfg['points']:
    v=residual(a,B,n)
    peaks=[i/(n-1) for i,e in enumerate(v) if abs(e-max(v))<1e-10] if control else [v.index(max(v))/(n-1)]
    test(max(v[0],v[-1])<=tol and ((max(v)>tol)==control),'seam')
    out['V3'].append(dict(pair='straight control' if control else name,n=n,end=max(v[0],v[-1]),peak=max(v),locations=peaks))
 out['V3_resolution']=[]
 for k in (32,64,128,256,512,1024):
  a=[(30*i/k,2*sin(2*pi*i/k)) for i in range(k+1)]
  b=[(30*i/8192,2*sin(2*pi*i/8192)) for i in range(8193)]
  v=residual(a,b,801)
  out['V3_resolution'].append([k,max(v),v.index(max(v))/800])
 s=obs['section']
 test(s['t']==1.2 and s['depth']==10 and not s['warnings'],'V4 settings')
 test(all(m[:4]==[1,0,0,1] for m in s['placements']),'V4 linear transform')
 test(s['regions']==1 and s['holes']==9 and s['valid'] and s['groups']==9,'V4 recorded topology')
 test(sorted(m[4:] for m in s['placements'])==sorted([25*i,10*i+20*j] for i in range(3) for j in range(3)),'V4 placement')
 from section_check import checked_area
 checked_area(s,load('section006.json'))
 out['V4_record_check_only']={k:s[k] for k in ('regions','holes','area','valid')}
 rho=4.42*1000*1e-12
 test(isclose(rho*1e9,4.42,rel_tol=1e-12),'density')
 out['rho_tonne_mm3']=rho
 return out
if __name__=='__main__':
 result=check()
 print(json.dumps(result,indent=2))
 if '--save' in sys.argv:
  (home/'results').mkdir(exist_ok=True)
  (home/'results/check.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
