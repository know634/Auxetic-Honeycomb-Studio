"""Regenerate public README illustrations with Python 3.10+ (stdlib only).
These are educational diagrams, not AHS's licensed geometry implementation.
Run from any directory: python tools/draw_readme_diagrams.py
"""
from pathlib import Path
from math import sin, cos, radians, degrees, atan2, hypot
from xml.etree import ElementTree as ET
import re
from html import escape

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'diagrams'
TEAL, INK, BLUE, AMBER, PALE, LINE = '#086d69','#153a46','#347bc3','#a76519','#f4f9f9','#c8dadd'
# Native Times New Roman first; metric-compatible Latin and Chinese serif fallbacks.
FONT_FAMILY = 'Times New Roman, Liberation Serif, Noto Serif CJK SC, SimSun, serif'

class SVG:
    def __init__(self,w,h,title):
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>',f'<rect width="{w}" height="{h}" rx="12" fill="{PALE}"/>', f'<g font-family="{FONT_FAMILY}">']
    def add(self,s): self.parts.append(s)
    def rect(self,x,y,w,h,fill='white',stroke=LINE,rx=8,extra=''):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" {extra}/>')
    def text(self,x,y,s,size=22,color=INK,bold=False,anchor='middle'):
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{"bold" if bold else "normal"}">{escape(s)}</text>')
    def path(self,d,stroke=TEAL,width=2,fill='none',dash=''):
        self.add(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(self,x,y,r,fill=BLUE): self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>')
    def save(self,name): (OUT/name).write_text('\n'.join(self.parts+['</g></svg>','']),encoding='utf-8')

def workflow():
    s=SVG(1120,354,'AHS and the mechanical metamaterials research workflow')
    s.rect(20,18,1080,48,TEAL,TEAL);s.text(560,49,'AHS  |  Mechanical metamaterials',25,'white',True)
    for i,(title,sub) in enumerate([('Cell Studio','Parametric cells & specimens'),('Geometry Editor','Custom cells & graded ribs'),('Simulation Studio','Supported compression scripts')]):
        x=34+364*i;s.rect(x,86,324,80);s.text(x+162,117,title,23,TEAL,True);s.text(x+162,144,sub,17)
    # Both design studios lead to analysis / manufacture; only Cell Studio feeds the supported preprocessor.
    s.path('M196 166 V185 H560 M560 166 V205',BLUE,2)
    s.path('M196 86 V76 H924 V86',AMBER,2,dash='5 5')
    s.path('M917 80 L924 86 L931 80',AMBER,2)
    s.rect(26,205,704,55,'#e2f1ef','#b7d7d3');s.text(378,239,'Geometry  •  Section / solid  •  Reports',22,TEAL,True)
    s.path('M924 166 V270 L924 280 M918 273 L924 280 L930 273',AMBER,2)
    for i,(title,sub) in enumerate([('CAD / CAM','DXF · STEP'),('Research figures','SVG · PDF'),('3D printing','STL')]):
        x=34+234*i;cx=x+108;s.path(f'M{cx} 260 V280 M{cx-5} 274 L{cx} 280 L{cx+5} 274',BLUE,2)
        s.rect(x,280,216,58);s.text(cx,304,title,17,INK,True);s.text(cx,326,sub,16,TEAL)
    s.rect(808,280,232,58);s.text(924,304,'Abaqus / CAE',17,INK,True);s.text(924,326,'Python · CSV',16,TEAL)
    s.save('research-workflow.svg')

def arrays():
    s=SVG(1120,402,'Three graded array patterns with fixed skeleton dimensions')
    for i,(name,desc) in enumerate([('Linear','1D gradient'),('Polar','Angular gradient'),('UV','2D ratio matrix')]):
        x=16+369*i;s.rect(x,16,350,336);s.text(x+175,48,name,26,TEAL,True);s.text(x+175,72,desc,18)
    def cell(cx,cy,ratio,rot=0):
        # Same re-entrant skeleton; only stroke width changes.
        s.add(f'<g transform="translate({cx} {cy}) rotate({rot})">');s.path('M-22 -22 H22 L10 0 L22 22 H-22 L-10 0 Z',TEAL,2.5*ratio);s.add('</g>')
    for i,r in enumerate([.7,1,1.3,1.6,1.9]):
        cell(64+i*62,187-i*13,r);s.text(64+i*62,245,f'{r:g}×',16)
    s.path('M52 273 L323 273 M316 268 L323 273 L316 278',BLUE,2);s.text(190,301,'Instance index',17)
    for i in range(8):
        a=i*45;cell(round(560+80*cos(radians(a)),2),round(187+80*sin(radians(a)),2),.6+.16*i,a+90)
    s.circle(560,187,4);s.text(560,315,'0° … 315°',17)
    U=[.8,1,1.2,1.4];V=[.7,1,1.3]
    for j,v in enumerate(V):
        for i,u in enumerate(U):
            cx=800+i*65;cy=121+j*62;s.add(f'<g transform="translate({cx} {cy})">');s.path('M-22 -22 H22 V22 H-22 Z',TEAL,2.5*u*v);s.text(0,5,f'{u*v:.2f}',16);s.add('</g>')
    s.text(925,318,'M[j,i] = v[j] × u[i]',19,INK,True)
    s.text(560,379,'Illustrative patterns · thickness changes, not skeleton scale',16,INK)
    s.save('super-array.svg')

def hierarchy():
    s=SVG(1120,370,'Recursive rib thickness model: 2 mm × 1.5 × instance ratio × 2')
    s.rect(404,16,312,61,TEAL,TEAL);s.text(560,41,'Super Array / parent group',20,'white',True);s.text(560,65,'r = 2.0',20,'white')
    s.path('M560 77 V96 H190 V113 M560 96 V113 M560 96 H930 V113',BLUE,2)
    for i,r in enumerate([.5,1,1.5]):
        cx=190+i*370;s.rect(cx-145,113,290,46);s.text(cx,143,f'Instance group  ·  r = {r:g}',21,TEAL,True);s.path(f'M{cx} 159 V177',BLUE,2)
        s.rect(cx-145,177,290,58);s.text(cx,201,'Atom  ·  t₀ = 2 mm',20,INK,True);s.text(cx,224,'r = 1.5',18)
        t=2*1.5*r*2;s.path(f'M{cx-90} 260 H{cx+90}',TEAL,4*t);s.text(cx,307,f't = {t:g} mm',25,TEAL,True)
    s.text(560,350,'The centreline is unchanged; only the section thickness is multiplied.',18)
    s.save('rib-hierarchy.svg')

def bounds():
    s=SVG(1120,384,'Actual V-shaped rib boundary at 1 mm and 2 mm thickness')
    scale=19
    for i,t in enumerate([1,2]):
        cx=280+560*i; origin=256; a=t/2; nx=2*a/(5**.5); ny=a/(5**.5); apex=a*(5**.5)
        def pt(x,y): return f'{cx+x*scale:.4f} {origin-y*scale:.4f}'
        points=[(-5-nx,10-ny),(0,-apex),(5+nx,10-ny),(5-nx,10+ny),(0,apex),(-5+nx,10+ny)]
        # Exact mitered junction and perpendicular end caps on the two segment example.
        s.path('M'+' L'.join(pt(x,y) for x,y in points)+' Z',TEAL,1,'#acd9d3')
        s.path('M'+pt(-5,10)+' L'+pt(0,0)+' L'+pt(5,10),INK,2)
        s.rect(cx-5*scale,origin-10*scale,10*scale,10*scale,'none',BLUE,0,extra='stroke-dasharray="6 5" stroke-width="2"')
        s.rect(cx-(5+nx)*scale,origin-(10+ny)*scale,2*(5+nx)*scale,(10+ny+apex)*scale,'none',AMBER,0,extra='stroke-dasharray="7 4" stroke-width="2"')
        s.text(cx,32,f'Rib thickness = {t} mm',22,TEAL,True);s.text(cx,330,f'Section min Y = −{apex:.6f} mm',20,AMBER,True)
    s.path('M310 363 H344',BLUE,2,dash='6 5');s.text(353,369,'Skeleton AABB',17,anchor='start');s.path('M610 363 H644',AMBER,2,dash='7 4');s.text(653,369,'Section AABB',17,anchor='start');s.save('section-boundary.svg')

def graded_envelope():
    """Compose a publication layout from the actual exported AHS section SVG.
    Geometry and centre/axis coordinates are copied, not re-created by the diagram tool.
    All numeric measurements below are derived from those vector coordinates.
    """
    source = OUT.parents[1] / 'examples' / 'geometry-editor' / 'GE-114-section.svg'
    ns = '{http://www.w3.org/2000/svg}'
    groups = {g.get('id'): g for g in ET.parse(source).getroot().findall(ns+'g')}
    def polygon(key): return [tuple(map(float, xy.split(','))) for xy in groups[key].find(ns+'polygon').get('points').split()]
    def point(key):
        c = groups[key].find(ns+'circle');return (float(c.get('cx')),float(c.get('cy')))
    def segments(key):
        return [[tuple(map(float,xy.split(','))) for xy in el.get('points').split()] for el in groups[key].findall(ns+'polyline')[:2]]
    def signed_area(ps):return sum(x*Y-y*X for (x,y),(X,Y) in zip(ps,ps[1:]+ps[:1]))/2
    def perimeter(ps):return sum(hypot(x-X,y-Y) for (x,y),(X,Y) in zip(ps,ps[1:]+ps[:1]))
    section = groups['SECTION'].find(ns+'path').get('d')
    rings = [[tuple(map(float, coord)) for coord in re.findall(r'([+-]?[0-9.]+(?:e[+-]?[0-9]+)?)\s+([+-]?[0-9.]+(?:e[+-]?[0-9]+)?)',r,re.I)] for r in section.split('Z') if r.strip()]
    aabb,obb,hull=[polygon(k) for k in ['AABB','OBB','CONVEX_HULL']]
    A,O,G=[point(k) for k in ['AABB','OBB','CENTROID']]
    ca,pa=segments('CENTROID_AXES'),segments('PRINCIPAL_AXES')
    # Reproduced measurements in mm, from the source's inverted SVG Y coordinates.
    aw=max(x for x,y in aabb)-min(x for x,y in aabb);ah=max(y for x,y in aabb)-min(y for x,y in aabb)
    edges=[(X-x,Y-y) for (x,y),(X,Y) in zip(obb,obb[1:]+obb[:1])]
    lengths=[hypot(x,y) for x,y in edges];i=max(range(4),key=lengths.__getitem__);ow=lengths[i];oh=lengths[(i+1)%4]
    angle=degrees(atan2(-edges[i][1],edges[i][0]))%180
    area=abs(sum(signed_area(r) for r in rings));harea=abs(signed_area(hull));hp=perimeter(hull)
    theta=degrees(atan2(-(pa[0][1][1]-pa[0][0][1]),pa[0][1][0]-pa[0][0][0]))
    s=SVG(1220,790,'AHS graded re-entrant patch: distinct section envelopes and axes')
    s.text(30,42,'Finite graded re-entrant cell patch',31,INK,True,'start')
    s.text(30,69,'Cross-section analysis  ·  6 independent instances  ·  geometry in mm',19,INK,False,'start')
    s.rect(24,92,728,681,'white',LINE,10)
    s.rect(770,92,426,681,'white',LINE,10)
    pts=aabb+obb+hull+[p for seg in ca+pa for p in seg];xl=min(x for x,y in pts);xr=max(x for x,y in pts);yt=min(y for x,y in pts);yb=max(y for x,y in pts)
    k=min(620/(xr-xl),590/(yb-yt));tx=388-k*(xl+xr)/2;ty=433-k*(yt+yb)/2
    def pxy(p):return p[0]*k+tx,p[1]*k+ty
    def dpath(ps,closed=False):return 'M'+' L'.join(f'{x:.6f} {y:.6f}' for x,y in map(pxy,ps))+(' Z' if closed else '')
    blue,amber,purple,red,grey='#2367a9','#a76519','#7845a5','#b94b43','#71818b'
    # Unified similarity transformation of the original material boundaries.
    s.add(f'<path d="{escape(section,quote=True)}" transform="translate({tx:.9f} {ty:.9f}) scale({k:.12f})" fill="#acd9d3" fill-rule="evenodd" stroke="{TEAL}" stroke-width="1.9" vector-effect="non-scaling-stroke"/>')
    for key,geom,color,dash in [('AABB',aabb,blue,'10 5'),('OBB',obb,amber,'7 4'),('Hull',hull,purple,'11 4 2 4')]:s.path(dpath(geom,True),color,2.4,dash=dash)
    for seg in ca:s.path(dpath(seg),grey,1.5,dash='7 4 2 4')
    for seg in pa:s.path(dpath(seg),red,1.65,dash='10 5')
    def plotlabel(x,y,name,color,anchor='start'):
        s.add(f'<text x="{x:.6f}" y="{y:.6f}" text-anchor="{anchor}" font-size="19" font-weight="bold" fill="{color}" stroke="white" stroke-width="3" stroke-linejoin="round" paint-order="stroke fill">{escape(name)}</text>')
    for coord,label,col,offset in [(A,'Cₐ',blue,(31,3)),(O,'Cₒ',amber,(9,-15)),(G,'G',red,(11,-11))]:
        x,y=pxy(coord);s.add(f'<circle cx="{x:.6f}" cy="{y:.6f}" r="5" fill="white" stroke="{col}" stroke-width="2.3"/>')
        if label=='G':s.circle(x,y,3.3,red)
        if label=='Cₐ':s.path(f'M{x+6:.6f} {y:.6f} H{x+25:.6f}',blue,1.05)
        plotlabel(x+offset[0],y+offset[1],label,col,'end' if offset[0]<0 else 'start')
    for seg,index,label,col,dx,dy in [(ca[0],1,'Xc',grey,8,-7),(ca[1],1,'Yc',grey,-8,-8),(pa[0],0,'U',red,-10,-7),(pa[1],0,'V',red,-10,15)]:
        x,y=pxy(seg[index]);plotlabel(x+dx,y+dy,label,col,'end' if dx<0 else 'start')
    s.text(46,123,'Section and envelopes',22,INK,True,'start')
    # Separate the numerical readouts and legend from the geometry, so rotated bounds never cross text.
    left=797;line_x=799;label_x=856
    def key(y,name,color,dash=''):
        s.path(f'M{line_x} {y-6} H{line_x+40}',color,2.5,dash=dash);s.text(label_x,y,name,22,color,True,'start')
    def note(y,t,size=20):s.text(label_x,y,t,size,INK,False,'start')
    s.text(left,125,'Reference domains',23,INK,True,'start')
    key(164,'AABB',blue,'10 5');note(192,f'{aw:.2f} × {ah:.2f} mm')
    key(233,'OBB',amber,'7 4');note(260,f'{ow:.2f} × {oh:.2f} mm');note(287,f'θ = {angle:.2f}°')
    key(329,'Convex hull',purple,'11 4 2 4');note(357,f'A = {harea:.2f} mm²');note(384,f'P = {hp:.2f} mm')
    s.path('M797 407 H1169',LINE,1)
    key(445,'Material section',TEAL);note(472,f'A = {area:.2f} mm²');note(499,f'Hull fill = {100*area/harea:.2f}%')
    s.path('M797 522 H1169',LINE,1)
    s.text(left,551,'Centres and axes',23,INK,True,'start')
    for row,name,meaning,col in [(582,'Cₐ','AABB centre',blue),(610,'Cₒ','OBB centre',amber),(638,'G','Material centroid',red)]:
        s.add(f'<circle cx="811" cy="{row-6}" r="4" fill="{col if name=="G" else "white"}" stroke="{col}" stroke-width="2"/>');s.text(830,row,name,20,col,True,'start');s.text(873,row,meaning,20,INK,False,'start')
    key(675,'Centroid axes',grey,'7 4 2 4');key(710,'Principal axes',red,'10 5');note(737,f'U: {theta:.2f}°')
    s.save('graded-envelope-example.svg')

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    for f in (workflow,arrays,hierarchy,bounds,graded_envelope): f()
