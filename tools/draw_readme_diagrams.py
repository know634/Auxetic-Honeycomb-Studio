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

def named(stem, zh):
    return stem + ('-ZH' if zh else '') + '.svg'


def workflow(zh=False):
    L = lambda en, cn: cn if zh else en
    s=SVG(1120,385,L('AHS: tools for mechanical metamaterials research','AHS：力学超材料研究工作流'))
    s.text(34,38,L('Mechanical metamaterials research workflow','力学超材料研究工作流'),26,INK,True,'start')
    for i,(title,sub,sub2) in enumerate([
        (L('Cell Studio','01 胞元工作台'),L('Parametric cellular structures','参数化胞元与有限阵列'),L('Prepare supported specimens','制备受支持的压缩试件')),
        (L('Geometry Editor','03 几何编辑器'),L('Custom cells and graded ribs','自定义胞元与梯度肋厚'),L('Edit planar structures','编辑平面结构')),
        (L('Simulation Studio','02 仿真工作台'),L('Compression model scripts','压缩建模脚本'),L('Results processing','结果后处理'))]):
        x=32+364*i;s.rect(x,64,328,99);s.text(x+164,92,title,23,TEAL,True);s.text(x+164,120,sub,17);s.text(x+164,143,sub2,17)
    s.path('M196 163 V193 H560 M560 163 V211',BLUE,2)
    s.path('M196 64 V51 H924 V64',AMBER,1.5,dash='5 5')
    s.path('M917 58 L924 64 L931 58',AMBER,2)
    s.rect(32,211,692,54,'#e2f1ef','#b7d7d3')
    s.text(378,244,L('Geometric characterization · sections · solids','几何表征 · 材料截面 · 拉伸实体'),22,TEAL,True)
    s.path('M924 163 V282 M918 276 L924 282 L930 276',AMBER,2)
    for i,(title,sub) in enumerate([(L('CAD / CAM','CAD / CAM'), 'DXF · STEP'),(L('Research figures','科研图件与计算书'),'SVG · PDF'),(L('3D printing','增材制造'),'STL')]):
        x=32+236*i;cx=x+110;s.path(f'M{cx} 265 V282 M{cx-5} 276 L{cx} 282 L{cx+5} 276',BLUE,2)
        s.rect(x,282,220,63);s.text(cx,308,title,18,INK,True);s.text(cx,330,sub,17,TEAL)
    s.rect(794,282,260,63);s.text(924,308,'Abaqus / CAE',20,INK,True);s.text(924,330,'Python · CSV',17,TEAL)
    s.text(560,371,L('Dashed arrow: only supported Cell Studio specimens enter script preparation.','琥珀色虚线：只有胞元工作台中受支持的试件可进入脚本建模流程。'),16,INK)
    s.save(named('research-workflow',zh))


def arrays(zh=False):
    L = lambda en, cn: cn if zh else en
    s=SVG(1120,430,L('Three forms of graded rib thickness in a cellular array','三种胞元阵列肋厚梯度设计'))
    for i,(name,desc) in enumerate([
        (L('Linear array','直线阵列'),L('Thickness vs position','沿直线方向变化')),
        (L('Polar array','环形阵列'),L('Thickness vs angular position','沿圆周角度变化')),
        (L('Two-direction array (UV)','二维阵列（UV）'),L('Column × row multiplier','列倍率 × 行倍率'))]):
        x=16+369*i;s.rect(x,16,350,350);s.text(x+175,48,name,24,TEAL,True);s.text(x+175,75,desc,18)
    def cell(cx,cy,k,rot=0,size=1):
        s.add(f'<g transform="translate({cx} {cy}) rotate({rot}) scale({size})">')
        s.path('M-22 -22 H22 L10 0 L22 22 H-22 L-10 0 Z',TEAL,3.1*k)
        s.add('</g>')
    for i,k in enumerate([.7,1,1.3,1.6,1.9]):
        cx=66+i*62;cell(cx,169,k,size=.95);s.text(cx,218,f'{k:g}×',18)
    s.path('M48 246 H330 M322 240 L330 246 L322 252',BLUE,2)
    s.text(190,273,L('Cell position','胞元位置'),18)
    s.text(190,324,L('Five independent multipliers','五个独立肋厚倍率'),17,TEAL)
    for i in range(8):
        a=i*45;cell(round(560+82*cos(radians(a)),2),round(194-82*sin(radians(a)),2),.7+.15*i,-a+90,.78)
    s.circle(560,194,4);s.path('M560 194 H615',BLUE,1.4,dash='4 3')
    s.text(612,211,'0°',15);s.text(560,326,'kᵢ = 0.70 + 0.15i',20,TEAL,True)
    s.text(560,349,L('i = 0…7 · CCW 45° steps','i = 0…7 · 逆时针间隔 45°'),16)
    U=[.8,1,1.2,1.4];V=[.7,1,1.3]
    for i,u in enumerate(U):s.text(824+i*65,103,f'{u:.1f}',17,BLUE,True)
    for j,v in enumerate(V):
        s.text(787,140+j*65,f'{v:.1f}',17,AMBER,True)
        for i,u in enumerate(U):
            cx=824+i*65;cy=135+j*65
            s.add(f'<g transform="translate({cx} {cy})">');s.path('M-22 -22 H22 V22 H-22 Z',TEAL,3*u*v);s.text(0,5,f'{u*v:.2f}',17);s.add('</g>')
    s.text(923,315,'M[j,i] = v[j] × u[i]',21,INK,True)
    s.text(923,344,L('U columns · V rows','U 为列方向 · V 为行方向'),17)
    s.text(560,397,L('Dimensionless multipliers vary thickness, not cell centreline dimensions.','倍率无量纲；改变实际肋厚，不缩放胞元中心线尺寸。'),18,INK)
    s.save(named('super-array',zh))


def hierarchy(zh=False):
    L = lambda en, cn: cn if zh else en
    s=SVG(1120,432,L('Control rib thickness at rib, cell and array levels','单肋、胞元与阵列整体的独立肋厚控制'))
    s.rect(379,18,362,63,TEAL,TEAL)
    s.text(560,44,L('Entire array','阵列整体'),23,'white',True);s.text(560,68,'k₃ = 2.0',20,'white')
    s.path('M560 81 V103 H190 V119 M560 103 V119 M560 103 H930 V119',BLUE,2)
    for i,k in enumerate([.5,1,1.5]):
        cx=190+i*370
        s.rect(cx-148,119,296,48);s.text(cx,149,L(f'Cell {i+1}  ·  k₂ = {k:g}',f'胞元 {i+1}  ·  k₂ = {k:g}'),22,TEAL,True)
        s.path(f'M{cx} 167 V185',BLUE,2)
        s.rect(cx-148,185,296,76)
        s.text(cx,214,L('Individual rib','基础肋单元'),22,INK,True)
        s.text(cx,242,'t₀ = 2 mm   ·   k₁ = 1.5',20)
        t=2*1.5*k*2
        # Square-ended and proportional material thickness; the centreline length is identical.
        s.rect(cx-94,291-2*t,188,4*t,TEAL,TEAL,rx=0)
        s.path(f'M{cx-94} 291 H{cx+94}', 'white', 1, dash='4 5')
        s.text(cx,339,f't = {t:g} mm',27,TEAL,True)
    s.text(560,378,'t = t₀ × k₁ × k₂ × k₃',24,INK,True)
    s.text(560,406,L('All k values are rib-thickness multipliers. The centreline is unchanged.','k 为无量纲肋厚倍率；三根肋的中心线长度相同。'),18)
    s.save(named('rib-hierarchy',zh))


def bounds(zh=False):
    L = lambda en, cn: cn if zh else en
    s=SVG(1120,400,L('V-shaped material section and centreline bounding boxes','V 形斜肋：骨架与材料截面包围盒'))
    scale=19
    for i,t in enumerate([1,2]):
        cx=280+560*i; origin=266; a=t/2; nx=2*a/(5**.5); ny=a/(5**.5); apex=a*(5**.5)
        def pt(x,y): return f'{cx+x*scale:.4f} {origin-y*scale:.4f}'
        points=[(-5-nx,10-ny),(0,-apex),(5+nx,10-ny),(5-nx,10+ny),(0,apex),(-5+nx,10+ny)]
        s.path('M'+' L'.join(pt(x,y) for x,y in points)+' Z',TEAL,1,'#acd9d3')
        s.path('M'+pt(-5,10)+' L'+pt(0,0)+' L'+pt(5,10),INK,2)
        s.rect(cx-5*scale,origin-10*scale,10*scale,10*scale,'none',BLUE,0,extra='stroke-dasharray="6 5" stroke-width="2"')
        s.rect(cx-(5+nx)*scale,origin-(10+ny)*scale,2*(5+nx)*scale,(10+ny+apex)*scale,'none',AMBER,0,extra='stroke-dasharray="7 4" stroke-width="2"')
        s.text(cx,32,L(f'Rib thickness = {t} mm',f'肋厚 = {t} mm'),22,TEAL,True)
        s.text(cx,340,L(f'Section min Y = −{apex:.6f} mm',f'截面最低 Y = −{apex:.6f} mm'),20,AMBER,True)
    s.path('M55 375 H90',BLUE,2,dash='6 5');s.text(99,381,L('Centreline bounding box (AABB)','骨架轴对齐包围盒（AABB）'),17,anchor='start')
    s.path('M473 375 H508',AMBER,2,dash='7 4');s.text(517,381,L('Section bounding box (AABB)','截面轴对齐包围盒（AABB）'),17,anchor='start')
    s.rect(910,365,25,15,'#acd9d3',TEAL,0);s.text(943,381,L('Material','材料截面'),17,anchor='start')
    s.save(named('section-boundary',zh))


def graded_envelope(zh=False):
    """Compose a publication layout from the actual exported AHS section SVG.
    Geometry and centre/axis coordinates are copied, not re-created by the diagram tool.
    All numeric measurements below are derived from those vector coordinates.
    """
    L = lambda en, cn: cn if zh else en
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
    s.text(30,42,L('Graded re-entrant cellular specimen','梯度内凹胞元试件'),31,INK,True,'start')
    s.text(30,69,L('Cross-section analysis  ·  Six independent cells  ·  Geometry in mm','截面分析 · 六个独立胞元 · 几何单位 mm'),19,INK,False,'start')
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
        text=f'<text x="{x:.6f}" y="{y:.6f}" text-anchor="{anchor}" font-size="19" font-weight="bold"'
        # Draw a white halo first, then coloured editable text; works without SVG paint-order support.
        s.add(text+f' fill="white" stroke="white" stroke-width="3" stroke-linejoin="round" aria-hidden="true">{escape(name)}</text>')
        s.add(text+f' fill="{color}">{escape(name)}</text>')
    for coord,label,col,offset in [(A,'Cₐ',blue,(31,3)),(O,'Cₒ',amber,(9,-15)),(G,'G',red,(11,-11))]:
        x,y=pxy(coord);s.add(f'<circle cx="{x:.6f}" cy="{y:.6f}" r="5" fill="white" stroke="{col}" stroke-width="2.3"/>')
        if label=='G':s.circle(x,y,3.3,red)
        if label=='Cₐ':s.path(f'M{x+6:.6f} {y:.6f} H{x+25:.6f}',blue,1.05)
        plotlabel(x+offset[0],y+offset[1],label,col,'end' if offset[0]<0 else 'start')
    for seg,index,label,col,dx,dy in [(ca[0],1,'Xc',grey,8,-7),(ca[1],1,'Yc',grey,-8,-8),(pa[0],0,'U',red,-10,-7),(pa[1],0,'V',red,-10,15)]:
        x,y=pxy(seg[index]);plotlabel(x+dx,y+dy,label,col,'end' if dx<0 else 'start')
    s.text(46,123,L('Section and envelopes','材料截面与包络线'),22,INK,True,'start')
    # Separate the numerical readouts and legend from the geometry, so rotated bounds never cross text.
    left=797;line_x=799;label_x=856
    def key(y,name,color,dash=''):
        s.path(f'M{line_x} {y-6} H{line_x+40}',color,2.5,dash=dash);s.text(label_x,y,name,22,color,True,'start')
    def note(y,t,size=20):s.text(label_x,y,t,size,INK,False,'start')
    s.text(left,125,L('Reference domains','几何参考域'),23,INK,True,'start')
    key(164,L('Axis-aligned box (AABB)','AABB · 轴对齐框'),blue,'10 5');note(192,f'{aw:.2f} × {ah:.2f} mm')
    key(233,L('Oriented box (OBB)','OBB · 最小面积定向框'),amber,'7 4');note(260,f'{ow:.2f} × {oh:.2f} mm');note(287,f'θ = {angle:.2f}°')
    key(329,L('Convex hull','凸包'),purple,'11 4 2 4');note(357,f'A = {harea:.2f} mm²');note(384,f'P = {hp:.2f} mm')
    s.path('M797 407 H1169',LINE,1)
    key(445,L('Material section','材料截面'),TEAL);note(472,f'A = {area:.2f} mm²');note(499,L('Hull fill = ','凸包填充率 = ')+f'{100*area/harea:.2f}%')
    s.path('M797 522 H1169',LINE,1)
    s.text(left,551,L('Centres and axes','中心与轴线'),23,INK,True,'start')
    for row,name,meaning,col in [(582,'Cₐ',L('AABB centre','AABB 中心'),blue),(610,'Cₒ',L('OBB centre','OBB 中心'),amber),(638,'G',L('Material centroid','材料形心'),red)]:
        s.add(f'<circle cx="811" cy="{row-6}" r="4" fill="{col if name=="G" else "white"}" stroke="{col}" stroke-width="2"/>');s.text(830,row,name,20,col,True,'start');s.text(873,row,meaning,20,INK,False,'start')
    key(675,L('Centroid axes','形心轴'),grey,'7 4 2 4');key(710,L('Principal axes','惯性主轴'),red,'10 5');note(737,f'U: {theta:.2f}°')
    s.save(named('graded-envelope-example',zh))

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    for f in (workflow,arrays,hierarchy,bounds,graded_envelope):
        for zh in (False,True): f(zh)
