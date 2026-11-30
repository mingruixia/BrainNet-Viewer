# Non-human brain surfaces

The [reference surface catalogue](../REFERENCE_SURFACES.md) covers all species. This collection also includes the [NMT v2 rhesus macaque midthickness mesh](NMT31Sym/README.md) and the [Waxholm Space rat whole-brain outline](WHS-SD-Rat/README.md).

## Common marmoset · Nencki–Monash

The [left cortical midthickness surface](Nencki-Monash/midthickness.lh.nv) and [matching area IDs](Nencki-Monash/labels.lh.txt) are ready to open in BrainNet Viewer. In **Data Sources**, add the mesh under **Surface Mesh** and the text file under **Surface Map**, then select **Validate and Load**. Use **Single View**, choose **Scalar Map** under **Visualization Settings → Surface**, and click **Apply**. **Automatic** boundaries outline areas. See the [English](../../../docs/manual/en/M06_Surface.md) or [Chinese manual](../../../docs/manual/zh-CN/M06_Surface.md).

| File | Contents |
| --- | --- |
| [midthickness.lh.nv](Nencki-Monash/midthickness.lh.nv) | BrainNet surface with 39,173 vertices and 78,016 triangles in the Nencki–Monash template space. |
| [labels.lh.txt](Nencki-Monash/labels.lh.txt) | One integer area ID per vertex, in the same order as the mesh. |
| [midthickness.lh.surf.gii](Nencki-Monash/midthickness.lh.surf.gii) | Original anatomical surface in GIFTI format. |
| [labels.lh.label.gii](Nencki-Monash/labels.lh.label.gii) | Original GIFTI labels and lookup table, including area names and colors. |

BrainNet Viewer converted the original GIFTI surface and labels to NV and plain text. The NV file preserves vertex coordinates, vertex order, triangle order and winding. Its face indices start at 1. The text file preserves the original area IDs. Use the atlas label table to look up an ID. Overlays must use the same anatomical reference space.

Credit the Marmoset Brain Connectivity Atlas ([atlas](https://www.marmosetbrain.org/), [connectivity browser](https://analytics.marmosetbrain.org/)) and cite [Majka et al., *Histology-Based Average Template of the Marmoset Cortex With Probabilistic Localization of Cytoarchitectural Areas*](https://doi.org/10.1016/j.neuroimage.2020.117625). The [original archive](https://www.marmosetbrain.org/static/materials/Nencki_Monash_surfaces_in_gifti_format.zip) and the two format conversions are distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [original notice](Nencki-Monash/license.txt) accompanies the data.

| File | SHA-256 |
| --- | --- |
| `labels.lh.label.gii` | `f4f9c6c168efe9ca2829846671b413df747b4c665406add10228cf05fd8983b5` |
| `labels.lh.txt` | `4c1267e29c454e67cbff1fba9a3d6666dce30aa0b3aa834a59cadfc6683d0f91` |
| `midthickness.lh.nv` | `181f2b1693350269f7182a2a336ddcc70b477b8ed6306871b9203af999986034` |
| `midthickness.lh.surf.gii` | `65922e5683efea55480fa9090790fc44e607da803762d55dc26b0dff987f4ac4` |

## Mouse · Allen CCFv3

The [whole-brain surface in BrainNet NV format](Allen-CCFv3/Allen_CCFv3_2017_root997_RASmm.nv) is the boundary of structure 997 (root) from the Allen 2017 annotation. The mesh uses RAS axes in millimetres and retains the Allen template origin. To overlay Allen points given in PIR micrometres, use `(z, -x, -y) / 1000`. Use **Single View** or **Overview** to display the intact surface. See the [coordinate and source notes](Allen-CCFv3/README.zh-CN.md) and the [Allen Institute terms](https://alleninstitute.org/legal/terms-of-use).

## Macaque resources available from their providers

| Reference | Format and source |
| --- | --- |
| Macaque F99 | BALSA provides native midthickness GIFTI surfaces for the [left](https://balsa.wustl.edu/file/v8x21) and [right](https://balsa.wustl.edu/file/pk30j) hemispheres. For the vertexwise gradient maps from Ma et al., use their matching [BrainNet F99 surface (.nv)](https://github.com/sofia1423/cortical-gradients-anchoring/blob/main/data/BrainMesh_Monkey_F99.nv). |
| Macaque M132 | [Markov et al., Fig. 1](https://doi.org/10.1093/cercor/bhs270) show the native left-hemisphere atlas and its transfer to F99. Select the reference matching the data: [native M132](https://sba.incf.org/macaque/MERetal14) or [M132 on F99](https://sba.incf.org/macaque/MERetal14_on_F99). |
