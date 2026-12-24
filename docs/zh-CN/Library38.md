[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Library38.md) · [FAQ](FAQ.md)

# Library38 · 38 个几何起点

![Library38](../../assets/library.png)

**v2.7.1** · 32 个平面构型、6 个空间构型。深线为首套预设，浅线为周期邻居。空间图为投影。全库见 [Cell Studio](Cell-Studio.md)，平面子集可在[画布](Geometry-Editor.md)编辑。

**来源标记**　D 明确构造规则 · F 文献图形重建 · V AHS 几何变体 · U 精确对应关系未定。链接用于追溯构型，单凭外形无法认定负泊松比。

60 套预设中 49 套支持生成 Abaqus/CAE 前处理建模脚本（Pre）；4 套理想铰和 7 套空间杆系需独立建模。预设标识对应软件选项：atlas 为图册预设、paper 为论文预设、legacy 为既有算例；equal、trial、second 为相应构型的其他预设名称。统计范围为[脚本生成](Simulation-Studio.md)。[首套预设数据](../../verification/results/catalogue.csv)按毫米、度、比例与数量记录。

[基准网格](#001) · [内凹构型](#005) · [连接星形](#007) · [手性网络](#010) · [曲肋](#018) · [旋转刚片](#022) · [加强与复合](#026) · [空间点阵](#033)

[核对每套预设的两种范围](Verification.md) · [构造推导](Derivations.md)

## 1 · 基准网格

<a id="001"></a>

### 001 · 正六边形 · 2D

<img src="../../assets/atlas/001.png" width="256" alt="001 正六边形">

等边错排 · **s · 边长**

可生成 Pre · atlas · [F1](<https://doi.org/10.1002/adem.201000140>)

<a id="002"></a>

### 002 · 方格 · 2D

<img src="../../assets/atlas/002.png" width="256" alt="002 方格">

沿正交方向复制 · **s · 边长**

可生成 Pre · atlas · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)

<a id="003"></a>

### 003 · 三角网格 · 2D

<img src="../../assets/atlas/003.png" width="256" alt="003 三角网格">

两个反向三角形构成菱形 · **s · 边长**

可生成 Pre · atlas · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)

<a id="004"></a>

### 004 · 笼目 · 2D

<img src="../../assets/atlas/004.png" width="256" alt="004 笼目">

围绕六边形布置三角形 · **s · 边长**

可生成 Pre · atlas · [D1](<https://mathworld.wolfram.com/KagomeLattice.html>)



## 2 · 内凹构型

<a id="005"></a>

### 005 · 双箭头 · 2D

<img src="../../assets/atlas/005.png" width="256" alt="005 双箭头">

两种斜率交替连接 · **α, β · 两组肋倾角**

可生成 Pre · legacy / atlas · [F1](<https://doi.org/10.3390/s23239544>) · [F2](<https://doi.org/10.1016/j.sna.2021.113218>)

<a id="006"></a>

### 006 · 内凹六边形 · 2D

<img src="../../assets/atlas/006.png" width="256" alt="006 内凹六边形">

转动腰部并按预设增加侧连杆 · **angle · 腰肋倾角**

可生成 Pre · legacy / atlas · [V1](<https://doi.org/10.1002/adem.201000140>)



## 3 · 连接星形

<a id="007"></a>

### 007 · 三星 · 2D

<img src="../../assets/atlas/007.png" width="256" alt="007 三星">

三臂与外部连接段分开构造 · **tip · 尖角**

可生成 Pre · atlas · [F1](<https://doi.org/10.1080/08927020500401139>)

<a id="008"></a>

### 008 · 四星 · 2D

<img src="../../assets/atlas/008.png" width="256" alt="008 四星">

四臂沿轴向连接 · **tip · 尖角**

可生成 Pre · legacy / atlas · [F1](<https://doi.org/10.1080/08927020500401139>)

<a id="009"></a>

### 009 · 六星 · 2D

<img src="../../assets/atlas/009.png" width="256" alt="009 六星">

六臂按三角周期重复 · **tip · 尖角**

可生成 Pre · atlas · [F1](<https://doi.org/10.1080/08927020500401139>)



## 4 · 手性网络

<a id="010"></a>

### 010 · 三手性 · 2D

<img src="../../assets/atlas/010.png" width="256" alt="010 三手性">

按局部旋向布置三肋 · **r, ℓ · 环半径与半肋长**

可生成 Pre · paper / legacy / atlas · [V1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="011"></a>

### 011 · 四手性 · 2D

<img src="../../assets/atlas/011.png" width="256" alt="011 四手性">

连接四条内公切线 · **r, ℓ · 环半径与半肋长**

可生成 Pre · paper / legacy / atlas · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="012"></a>

### 012 · 六手性 · 2D

<img src="../../assets/atlas/012.png" width="256" alt="012 六手性">

六条内公切线与对齐的周期基 · **r, ℓ · 环半径与半肋长**

可生成 Pre · paper / legacy / atlas · [D1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="013"></a>

### 013 · 反三手性 · 2D

<img src="../../assets/atlas/013.png" width="256" alt="013 反三手性">

三个外切接触 · **r, ℓ · 环半径与半肋长**

可生成 Pre · paper / legacy / atlas / second · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="014"></a>

### 014 · 反四手性 · 2D

<img src="../../assets/atlas/014.png" width="256" alt="014 反四手性">

交替方格连接 · **r, ℓ · 环半径与半肋长**

可生成 Pre · paper / legacy / atlas · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="015"></a>

### 015 · 混合三手性 · 2D

<img src="../../assets/atlas/015.png" width="256" alt="015 混合三手性">

四环构成阶梯单元 · **r · 环半径**

可生成 Pre · equal / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)

<a id="016"></a>

### 016 · 混合四手性 · 2D

<img src="../../assets/atlas/016.png" width="256" alt="016 混合四手性">

内外切点组合 · **r · 环半径**

可生成 Pre · equal / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)

<a id="017"></a>

### 017 · 混合六手性 · 2D

<img src="../../assets/atlas/017.png" width="256" alt="017 混合六手性">

相邻列旋向相反 · **r · 环半径**

可生成 Pre · equal / trial / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)



## 5 · 曲肋

<a id="018"></a>

### 018 · 三角马蹄 · 2D

<img src="../../assets/atlas/018.png" width="256" alt="018 三角马蹄">

三角网格上拼接反向弧对 · **span · 端点跨度**

可生成 Pre · legacy / atlas · [D1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="019"></a>

### 019 · 笼目马蹄 · 2D

<img src="../../assets/atlas/019.png" width="256" alt="019 笼目马蹄">

六条曲边围孔 · **span · 端点跨度**

可生成 Pre · legacy / atlas · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="020"></a>

### 020 · 六边形马蹄 · 2D

<img src="../../assets/atlas/020.png" width="256" alt="020 六边形马蹄">

三臂放在六边形网格上 · **span · 端点跨度**

可生成 Pre · legacy / atlas · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="021"></a>

### 021 · 正弦蜂窝 · 2D

<img src="../../assets/atlas/021.png" width="256" alt="021 正弦蜂窝">

方格每跨一个周期 · **amp · 波幅**

可生成 Pre · atlas · [F1](<https://doi.org/10.1016/j.eml.2017.09.012>)



## 6 · 旋转刚片

<a id="022"></a>

### 022 · 旋转三角形 · 2D

<img src="../../assets/atlas/022.png" width="256" alt="022 旋转三角形">

成对等边三角形共享转点 · **opening · 张开角**

受限 · 理想铰 · atlas · [D1](<https://doi.org/10.1007/s10853-006-6339-8>)

<a id="023"></a>

### 023 · 旋转方片 · 2D

<img src="../../assets/atlas/023.png" width="256" alt="023 旋转方片">

相邻方片反向转动 · **opening · 张开角**

受限 · 理想铰 · atlas · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)

<a id="024"></a>

### 024 · 旋转矩形 I · 2D

<img src="../../assets/atlas/024.png" width="256" alt="024 旋转矩形 I">

同类边围孔 · **opening · 张开角**

受限 · 理想铰 · atlas · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)

<a id="025"></a>

### 025 · 旋转矩形 II · 2D

<img src="../../assets/atlas/025.png" width="256" alt="025 旋转矩形 II">

长短边交替围孔 · **opening · 张开角**

受限 · 理想铰 · atlas · [D1](<https://doi.org/10.1143/JPSJ.74.2866>)



## 7 · 加强与复合

<a id="026"></a>

### 026 · 椭圆环加强 · 2D

<img src="../../assets/atlas/026.png" width="256" alt="026 椭圆环加强">

环连接内凹尖端 · **ringWidth · 环壁宽度**

可生成 Pre · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="027"></a>

### 027 · 交叉加强 · 2D

<img src="../../assets/atlas/027.png" width="256" alt="027 交叉加强">

对角肋在交叉处合并 · **t · 壁厚**

可生成 Pre · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="028"></a>

### 028 · 菱形加强 · 2D

<img src="../../assets/atlas/028.png" width="256" alt="028 菱形加强">

四个顶点连接外框 · **t · 壁厚**

可生成 Pre · atlas · [F1](<https://doi.org/10.3390/polym16213082>)

<a id="029"></a>

### 029 · 内桁架加强 · 2D

<img src="../../assets/atlas/029.png" width="256" alt="029 内桁架加强">

对称轴上两个可调节点 · **t · 壁厚**

可生成 Pre · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="030"></a>

### 030 · 自相似加强 · 2D

<img src="../../assets/atlas/030.png" width="256" alt="030 自相似加强">

缩放内框并连接外框 · **t · 壁厚**

可生成 Pre · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="031"></a>

### 031 · 分支内凹加强 · 2D

<img src="../../assets/atlas/031.png" width="256" alt="031 分支内凹加强">

对称支肋配合拉结 · **t · 壁厚**

可生成 Pre · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="032"></a>

### 032 · 内凹双箭头 · 2D

<img src="../../assets/atlas/032.png" width="256" alt="032 内凹双箭头">

箭尖与腰部配准待核 · **t · 壁厚**

可生成 Pre · atlas · [U1](<https://doi.org/10.1016/j.tws.2026.115599>)



## 8 · 空间点阵

<a id="033"></a>

### 033 · 简单立方体 · 3D

<img src="../../assets/atlas/033.png" width="256" alt="033 简单立方体">

十二条棱形成骨架 · **a · 立方体尺寸**

受限 · 空间杆系 · atlas · [D1](<https://doi.org/10.3390/ma12040635>)

<a id="034"></a>

### 034 · 体心立方 · 3D

<img src="../../assets/atlas/034.png" width="256" alt="034 体心立方">

中心向八个角点放射 · **a · 立方体尺寸**

受限 · 空间杆系 · atlas · [F1](<https://doi.org/10.1016/j.ijmecsci.2012.12.004>) · [F2](<https://doi.org/10.4203/ccc.10.3.5>)

<a id="035"></a>

### 035 · 八面体桁架 · 3D

<img src="../../assets/atlas/035.png" width="256" alt="035 八面体桁架">

连接面心立方近邻 · **a · 立方体尺寸**

受限 · 空间杆系 · atlas · [D1](<https://doi.org/10.1016/S0022-5096(01)00010-2>)

<a id="036"></a>

### 036 · 空间双箭头 · 3D

<img src="../../assets/atlas/036.png" width="256" alt="036 空间双箭头">

正交箭头面按局部节距布置 · **d · 杆径**

受限 · 空间杆系 · legacy / atlas · [U1](<https://doi.org/10.1002/pssb.201600015>)

<a id="037"></a>

### 037 · 空间内凹 · 3D

<img src="../../assets/atlas/037.png" width="256" alt="037 空间内凹">

内收框架的直接连接待核 · **d · 杆径**

受限 · 空间杆系 · atlas · [U1](<https://doi.org/10.4203/ccc.10.3.5>)

<a id="038"></a>

### 038 · 空间星形 · 3D

<img src="../../assets/atlas/038.png" width="256" alt="038 空间星形">

交替叠层并以斜杆拉结 · **d · 杆径**

受限 · 空间杆系 · atlas · [V1](<https://doi.org/10.4203/ccc.10.3.5>)
