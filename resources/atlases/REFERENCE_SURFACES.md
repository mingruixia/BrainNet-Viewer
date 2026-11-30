# Reference brain surfaces · 标准脑曲面

In **Data Sources → Surface Mesh**, open the `.nv` file for your anatomical template. A vertex map must use the same mesh and vertex order. Nodes or volumes need coordinates in the same anatomical space. The resource notes give the hemisphere order, units, origin, source and license.

在 **Data Sources → Surface Mesh** 中打开与研究数据匹配的 `.nv` 文件。逐顶点数据须对应同一网格及顶点顺序，节点和体图须与曲面处于同一解剖空间。点击模板名称可查看坐标、来源及使用条款。

## Download from this repository · 仓库内下载

| Species · 物种 | Template · 模板 | Surface and intended use · 曲面与用途 |
| --- | --- | --- |
| Human · 人 | [ICBM152 and Ch2](../../src/matlab/BrainNetViewer/Data/SurfTemplate) | Standard adult display surfaces supplied with BNV. Choose the specific reference used for the analysis. 成人标准脑显示曲面，按分析使用的模板选择。 |
| Human · 人 | [FreeSurfer fsaverage5](human/fsaverage5/README.md) | Bilateral pial cortex for a matching fsaverage5 map. Values run left hemisphere first, then right. 成人双侧大脑皮层软脑膜面，顶点数据按左、右半球顺序排列。 |
| Human · 人 | [SUIT](human/SUIT/README.md) | Cerebellar pial surface and flatmap with corresponding vertices. Use the 3D surface for anatomical coordinates or the flatmap for precomputed SUIT vertex values. 成人小脑三维曲面与展开图共用顶点顺序，展开图用于显示已投射的顶点数据。 |
| Rhesus macaque · 恒河猴 | [NMT v2 / NMT31Sym](nonhuman/NMT31Sym/README.md) | Bilateral mid-cortical surface of the symmetric template. 对称模板的双侧皮层中层面，适合显示配准到该模板的数据。 |
| Common marmoset · 普通狨猴 | [Nencki–Monash](nonhuman/Nencki-Monash) | Left cortical midthickness surface with corresponding area labels. 左半球皮层中层面，附逐顶点脑区编号。 |
| Mouse · 小鼠 | [Allen CCFv3](nonhuman/Allen-CCFv3/README.zh-CN.md) | Whole-brain boundary of the 2017 annotation (structure 997) in RAS millimetres, with the original origin. 全脑外轮廓，保留 Allen 模板原点。 |
| Rat · 大鼠 | [Waxholm Space, Sprague Dawley](nonhuman/WHS-SD-Rat/README.md) | Whole-brain outline derived from the v1.01 MRI/DTI template mask. Use for anatomy in native WHS rat space. 基于 v1.01 模板脑掩模提取的全脑外表面，适合显示同空间节点。 |

## Download from the providers · 从原作者获取

| Reference · 参考模板 | Application and selection · 用途与选择 |
| --- | --- |
| Adult human **fsLR 32k** · 成人大脑皮层 | For HCP-style surface maps, obtain the [left](https://templateflow.s3.amazonaws.com/tpl-fsLR/tpl-fsLR_den-32k_hemi-L_midthickness.surf.gii) and [right](https://templateflow.s3.amazonaws.com/tpl-fsLR/tpl-fsLR_den-32k_hemi-R_midthickness.surf.gii) midthickness meshes from [TemplateFlow](https://github.com/templateflow/tpl-fsLR). 匹配左右半球、网格密度和顶点顺序。CIFTI 数据还需按其脑模型索引对应到完整曲面。 |
| Neonatal human **dHCP** · 新生儿皮层 | The [dHCP cortical surface templates](https://brain-development.org/brain-atlases/atlases-from-the-dhcp-project/cortical-surface-template/) span 28–44 weeks postmenstrual age. 选择与数据匹配的周龄、半球和参考空间，区分每周的原生模板与重采样至 40 周的模板。 |
| Adult human **BigBrain** · 成人组织学脑模板 | [BigBrain maps and models](https://bigbrainproject.org/maps-and-models.html) include surface models derived from a high-resolution histological reconstruction of one adult brain. 适合展示与该标本配准的组织学或皮层分层数据。 |
| Rhesus macaque **Yerkes19** · 恒河猴 | See the [BALSA reference](https://balsa.wustl.edu/reference/show/976nz) for the [left](https://balsa.wustl.edu/file/6Vlrl) and [right](https://balsa.wustl.edu/file/Z4ql1) midthickness surfaces. 用于 Yerkes19 参考空间中的表面数据。 |
| Macaque **F99 / M132** · 猕猴 | The [macaque resource notes](nonhuman/README.md#macaque-resources-available-from-their-providers) link to F99 surfaces and identify the native M132 atlas and its transfer to F99. 使用 M132 时请核对研究使用的是原生图谱，还是映射到 F99 的版本。 |

The provider links lead to their distributions and terms. For anatomical overlays, the same species and the same units alone do not establish correspondence. 同一物种可有多套标准空间。叠加前请确认模板名称和版本，并核对研究所用的配准或表面映射。
