# FreeSurfer fsaverage5 pial surface

This adult human reference mesh displays the pial (outer cortical) surface in FreeSurfer's fsaverage5 vertex order. Load `fsaverage5_pial_bilateral.nv` as a surface in BrainNet Viewer. A bilateral vertex map must have 20,484 entries, with left-hemisphere values first (rows 1–10,242), followed by right-hemisphere values (rows 10,243–20,484). The mesh carries no regions or labels.

## Geometry

The coordinates are the original FreeSurfer fsaverage5 surface RAS coordinates in millimetres. Use coordinates in that surface frame, or a map already registered to the same mesh and vertex order. Overlays in a volume template such as MNI152, or in fsLR surface space, need an explicitly established correspondence.

BrainNet Viewer concatenated the two source hemispheres and converted their triangle indices to the one-based NV convention. The right-hemisphere indices include an offset of 10,242. No vertex was transformed, resampled or reordered. Triangle winding is preserved. Each hemisphere has 10,242 vertices and 20,480 triangles.

## Source, licence and citation

- Source data: [FreeSurfer v7.4.1, distribution/average/fsaverage5.tar.gz](https://github.com/freesurfer/freesurfer/blob/v7.4.1/distribution/average/fsaverage5.tar.gz). The two original members are `fsaverage5/surf/lh.pial` and `fsaverage5/surf/rh.pial`.
- FreeSurfer data are provided by The General Hospital Corporation under the [FreeSurfer Software License Agreement, version 1.0 (February 2011)](https://github.com/freesurfer/freesurfer/blob/v7.4.1/LICENSE.txt). The attribution and licence terms for this format-converted derivative are included in [LICENSE-FreeSurfer.txt](LICENSE-FreeSurfer.txt).
- Surface-based registration: Fischl B, Sereno MI, Tootell RBH, Dale AM (1999). High-resolution intersubject averaging and a coordinate system for the cortical surface. *Human Brain Mapping* 8, 272–284. [DOI](https://doi.org/10.1002/%28SICI%291097-0193%281999%298%3A4%3C272%3A%3AAID-HBM10%3E3.0.CO%3B2-4).

| File | SHA-256 |
| --- | --- |
| Upstream archive | `d36756e40c53e920749ee19314c35f90b37a32e74e96d1aedb46ed273a7c7020` |
| Source lh.pial | `d3e772b74f39ed7a979d78dab5b98d1fe5916f1354b52d05c23b85a8080b72bd` |
| Source rh.pial | `64440462e8d1cec650d100c0fb16cb4704937e19e0bc42f58997a6a09e5e536b` |
| fsaverage5_pial_bilateral.nv | `84b1e4b93a406844618cfedbe911c3188155ae003e8db6135a2aa5ca06024c0c` |

The BrainNet Viewer surface reader reproduced every source coordinate and triangle after reversing the index offset. The two original hemispheres also match the independent fsaverage5 pial meshes distributed with [Nilearn 0.12.1](https://github.com/nilearn/nilearn/tree/0.12.1/nilearn/datasets/data/fsaverage5).
