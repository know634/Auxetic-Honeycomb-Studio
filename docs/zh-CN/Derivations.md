[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Derivations.md) · [FAQ](FAQ.md)

# 构造与推导

从[图鉴](Library38.md)查图，在[构型表](../../verification/results/catalogue.csv)对照首套预设的参数、周期向量与来源。核对编号和预设。下面两个例子都能手算。

## 012 · 六手性

![012 圆心、切点和半肋中点](../../figures/hexachiral.png)

取圆心 O 为原点，内公切线段中点为 M，切点为 A。OA 和 AM 正交，长度为 r 和 ℓ，单位 mm。将 O 关于 M 中心对称得到下一圆心。

$$
h=|OM|=\sqrt{r^2+\ell^2},\qquad D=2h,\qquad L=2\ell.
$$

令 u 为指向相邻圆心的单位向量，J 为逆时针旋转 90° 的算子。选定一种手性，径向单位法向 n 与切点为

$$
n=(r u-\ell Ju)/h,\qquad A=r n,\qquad B=D u-r n.
$$

由 u · n = r/h 得 (B − A) · n = 0，切肋正交条件成立。换掉 J 项的符号得到镜像切线。将 u 每次旋转 60° 得到六个邻居。

$$
T_1=(D,0),\qquad T_2=(D/2,\sqrt{3}D/2).
$$

![012 下方首切点、切线倾角与两条周期向量](../../assets/diagrams/basis012.svg)

取 r = 10、ℓ = 20 mm，u = (1, 0)，得 A ≈ (4.47214, −8.94427) mm，T₂ ≈ (22.36068, 38.72983) mm。肋相对 u 的方向角为 arctan(r/ℓ) = 26.565°。面板按构造参考线取 θ = arctan(ℓ/r) − 30° = 33.435°。

图中参数对应下方切点的构造方向。[计算书](Engineering-Reports.md)采用论文预设（paper），水平周期方向的切点位于圆心上方；该方向可由公式中含 J 项的符号反转得到。成壁后可继续读[截面积分](Physical-Properties.md)。

## 006 · 正弦曲线锁端

![006 · L = 30 mm](../../assets/wave.png)

取长度为 L 的有向弦，相位 s 按周期数计，纵坐标为 A sin(2πs)。从 p 到 q 的端点高差为 d。正跨度 W 要求 q > p 且 |d| < L。

$$
d=A[\sin(2\pi q)-\sin(2\pi p)],\quad W=\sqrt{L^2-d^2},\quad \lambda=\frac{W}{q-p}.
$$

减去起点纵坐标，相对弦方向旋转 −atan2(d,W)，对齐起点。末端向量 (W,d) 此时与弦同向，长度为 L。

| L (mm) | A (mm) | p → q | d (mm) | λ (mm) | Rotation / 转角 |
|---:|---:|---:|---:|---:|---:|
| 30 | 2 | 0 → 1 | 0 | 30 | 0° |
| 30 | 2 | 0 → 0.75 | −2 | 39.91101 | +3.823° |

先统一方向和平移量，再按等弧长比例取点。整周期正弦与弦在两端和中点重合，四分之一周期处仍差 2 mm。可运行 [V2 和 V3](../../verification/README.md)，或[动手替边](Geometry-Editor.md)。

![V3 接缝偏差和采样密度](../../figures/seam.png)

直线邻边和匹配波形都能对上端点。按弧长比例比较内部点，再加密采样。右图以 8192 段离散曲线作为数值参考。

## 001–038 · 逐项构造索引


### 基准网格

- [001](Library38.md#001) **正六边形** · 等边错排 · s · 边长 · [F1](<https://doi.org/10.1002/adem.201000140>)
- [002](Library38.md#002) **方格** · 沿正交方向复制 · s · 边长 · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)
- [003](Library38.md#003) **三角网格** · 两个反向三角形构成菱形 · s · 边长 · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)
- [004](Library38.md#004) **笼目** · 围绕六边形布置三角形 · s · 边长 · [D1](<https://mathworld.wolfram.com/KagomeLattice.html>)

### 内凹构型

- [005](Library38.md#005) **双箭头** · 两种斜率交替连接 · α, β · 两组肋倾角 · [F1](<https://doi.org/10.3390/s23239544>) · [F2](<https://doi.org/10.1016/j.sna.2021.113218>)
- [006](Library38.md#006) **内凹六边形** · 转动腰部并按预设增加侧连杆 · angle · 腰肋倾角 · [V1](<https://doi.org/10.1002/adem.201000140>)

### 连接星形

- [007](Library38.md#007) **三星** · 三臂与外部连接段分开构造 · tip · 尖角 · [F1](<https://doi.org/10.1080/08927020500401139>)
- [008](Library38.md#008) **四星** · 四臂沿轴向连接 · tip · 尖角 · [F1](<https://doi.org/10.1080/08927020500401139>)
- [009](Library38.md#009) **六星** · 六臂按三角周期重复 · tip · 尖角 · [F1](<https://doi.org/10.1080/08927020500401139>)

### 手性网络

- [010](Library38.md#010) **三手性** · 按局部旋向布置三肋 · r, ℓ · 环半径与半肋长 · [V1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [011](Library38.md#011) **四手性** · 连接四条内公切线 · r, ℓ · 环半径与半肋长 · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [012](Library38.md#012) **六手性** · 六条内公切线与对齐的周期基 · r, ℓ · 环半径与半肋长 · [D1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [013](Library38.md#013) **反三手性** · 三个外切接触 · r, ℓ · 环半径与半肋长 · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [014](Library38.md#014) **反四手性** · 交替方格连接 · r, ℓ · 环半径与半肋长 · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [015](Library38.md#015) **混合三手性** · 四环构成阶梯单元 · r · 环半径 · [F1](<https://doi.org/10.1002/pssb.200777704>)
- [016](Library38.md#016) **混合四手性** · 内外切点组合 · r · 环半径 · [F1](<https://doi.org/10.1002/pssb.200777704>)
- [017](Library38.md#017) **混合六手性** · 相邻列旋向相反 · r · 环半径 · [F1](<https://doi.org/10.1002/pssb.200777704>)

### 曲肋

- [018](Library38.md#018) **三角马蹄** · 三角网格上拼接反向弧对 · span · 端点跨度 · [D1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [019](Library38.md#019) **笼目马蹄** · 六条曲边围孔 · span · 端点跨度 · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [020](Library38.md#020) **六边形马蹄** · 三臂放在六边形网格上 · span · 端点跨度 · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [021](Library38.md#021) **正弦蜂窝** · 方格每跨一个周期 · amp · 波幅 · [F1](<https://doi.org/10.1016/j.eml.2017.09.012>)

### 旋转刚片

- [022](Library38.md#022) **旋转三角形** · 成对等边三角形共享转点 · opening · 张开角 · [D1](<https://doi.org/10.1007/s10853-006-6339-8>)
- [023](Library38.md#023) **旋转方片** · 相邻方片反向转动 · opening · 张开角 · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)
- [024](Library38.md#024) **旋转矩形 I** · 同类边围孔 · opening · 张开角 · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)
- [025](Library38.md#025) **旋转矩形 II** · 长短边交替围孔 · opening · 张开角 · [D1](<https://doi.org/10.1143/JPSJ.74.2866>)

### 加强与复合

- [026](Library38.md#026) **椭圆环加强** · 环连接内凹尖端 · ringWidth · 环壁宽度 · [V1](<https://doi.org/10.3390/polym16213082>)
- [027](Library38.md#027) **交叉加强** · 对角肋在交叉处合并 · t · 壁厚 · [V1](<https://doi.org/10.3390/polym16213082>)
- [028](Library38.md#028) **菱形加强** · 四个顶点连接外框 · t · 壁厚 · [F1](<https://doi.org/10.3390/polym16213082>)
- [029](Library38.md#029) **内桁架加强** · 对称轴上两个可调节点 · t · 壁厚 · [V1](<https://doi.org/10.3390/polym16213082>)
- [030](Library38.md#030) **自相似加强** · 缩放内框并连接外框 · t · 壁厚 · [V1](<https://doi.org/10.3390/polym16213082>)
- [031](Library38.md#031) **分支内凹加强** · 对称支肋配合拉结 · t · 壁厚 · [V1](<https://doi.org/10.3390/polym16213082>)
- [032](Library38.md#032) **内凹双箭头** · 箭尖与腰部配准待核 · t · 壁厚 · [U1](<https://doi.org/10.1016/j.tws.2026.115599>)

### 空间点阵

- [033](Library38.md#033) **简单立方体** · 十二条棱形成骨架 · a · 立方体尺寸 · [D1](<https://doi.org/10.3390/ma12040635>)
- [034](Library38.md#034) **体心立方** · 中心向八个角点放射 · a · 立方体尺寸 · [F1](<https://doi.org/10.1016/j.ijmecsci.2012.12.004>) · [F2](<https://doi.org/10.4203/ccc.10.3.5>)
- [035](Library38.md#035) **八面体桁架** · 连接面心立方近邻 · a · 立方体尺寸 · [D1](<https://doi.org/10.1016/S0022-5096(01)00010-2>)
- [036](Library38.md#036) **空间双箭头** · 正交箭头面按局部节距布置 · d · 杆径 · [U1](<https://doi.org/10.1002/pssb.201600015>)
- [037](Library38.md#037) **空间内凹** · 内收框架的直接连接待核 · d · 杆径 · [U1](<https://doi.org/10.4203/ccc.10.3.5>)
- [038](Library38.md#038) **空间星形** · 交替叠层并以斜杆拉结 · d · 杆径 · [V1](<https://doi.org/10.4203/ccc.10.3.5>)
