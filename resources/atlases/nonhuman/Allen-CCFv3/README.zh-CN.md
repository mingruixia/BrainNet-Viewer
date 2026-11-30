# Allen CCFv3 小鼠全脑参考曲面

[Allen_CCFv3_2017_root997_RASmm.nv](Allen_CCFv3_2017_root997_RASmm.nv) 是 Allen Institute 小鼠 CCFv3 的全脑外表面，对应 `annotation/ccf_2017` 中的 `root`（结构编号 997）。曲面包含 49,324 个顶点和 98,638 个三角形，用于给小鼠节点和连边提供解剖背景。脑区分割标签由 Allen 单独提供。文件源自 [Allen Institute 原始 Wavefront OBJ](https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf/annotation/ccf_2017/structure_meshes/997.obj)。

## 在 BNV 中使用

在 **Data Sources → Surface Mesh → Add** 中选择 `.nv`，点击 **Validate and Load**，选择 **Single View** 后点击 **Apply**。查看多个方向可选 **Overview**。此文件采用 CCF 模板角点原点，叠加网络时请关闭按 X=0 筛选跨半球连边的选项；解剖分区请使用同版本的小鼠图谱。

## 节点坐标

源 OBJ 坐标 `(x, y, z)` 的单位是微米，三个轴的正方向依次为后、下、右。NV 使用毫米，三个轴的正方向依次为右、前、上（RAS）。转换只变更轴序、方向及单位，保留 Allen 原点、顶点顺序、三角面索引和绕序。原文件中全部三角形均保留。[Allen 参考空间说明](https://brain-map.org/support/documentation/adult-mouse-brain-reference-atlas)

对使用同一 Allen 2017 参考空间、同一原点的物理坐标（微米），请按下式填写 BNV 节点的前三列：

```text
X =  z / 1000
Y = -x / 1000
Z = -y / 1000
```

例如，Allen 坐标 `(6000, 3000, 5000)` 对应 BNV 坐标 `(5, -6, -3)` mm。体素索引应先按源图像的轴序、原点和体素间距换算为物理坐标。使用 bregma 立体定位坐标的数据应先转换到相同的 CCF 参考空间。

## 来源和引用

网格由 Allen Institute for Brain Science 提供。研究中使用时请注明 Allen Mouse Brain Common Coordinate Framework v3，引用 Wang et al., *Cell* (2020)，并遵守 Allen Institute 对研究及其他非商业用途的使用和署名条款。[原始论文](https://doi.org/10.1016/j.cell.2020.04.007) · [Allen 使用条款](https://alleninstitute.org/legal/terms-of-use) · [Allen 引用说明](https://alleninstitute.org/legal/citation-policy)

| 文件 | SHA-256 |
| --- | --- |
| 源文件 `997.obj` | `400100fd2e162f864b928a01fbcfbdcf34aa1a47bdde11f042be2442c77951eb` |
| 本地 NV | `ef573b2e55dc9d0113342021ab1754ccb5d23dc2ef02613232aab9e86d6a5d03` |
