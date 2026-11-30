# Waxholm Space Sprague Dawley rat reference surface

Open `WHS_SD_rat_brainmask_v1.01_RASmm.nv` as a surface to display results expressed in the MRI/DTI template's native Waxholm Space. The mesh follows the outer boundary of the whole-brain mask, including its caudal extension. Use the matching template to locate nodes and volumes. Volumetric parcellations and their region labels are available separately from the [atlas project](https://www.nitrc.org/projects/whs-sd-atlas/).

## Source and coordinates

BrainNet Viewer derived this mesh from [WHS_SD_rat_brainmask_v1.01.nii.gz](https://www.nitrc.org/frs/downloadlink.php/9425), distributed with the [v1.01 MRI/DTI template](https://www.nitrc.org/frs/?group_id=1081). The version number refers to the anatomical template mask. Coordinates follow the source NIfTI header in millimetres, increasing to the right, anteriorly and superiorly. In zero-based voxel indices, (244, 623, 248) corresponds to (0, 0, 0) mm. The native qform and sform agree; the original voxel spacing is 0.0390625 mm on all axes.

The conversion averaged scaled mask values in blocks of 4 × 4 × 4 voxels. Each average was placed at its source block centre. VTK Flying Edges extracted the 0.5 isosurface on the resulting 0.15625 mm grid. The largest connected boundary was retained, and its vertices were mapped into millimetres using the source affine. The resulting single surface has 80,452 vertices and 160,912 triangles. It preserves the native position and includes both sides of the brain. Use matching volumes for fine anatomical detail and regional labels.

| File | SHA-256 |
| --- | --- |
| Source mask (.nii.gz) | `13068f2e7ce7cc096ad93fd737bdd1dc2472867fb3f17664e02cec3f23d347f1` |
| BrainNet Viewer surface (.nv) | `b1c40d2947785ad1fe86d5dd1faebea17192713a63db0a88bce421f969a826f9` |

## Attribution and license

Source data by Eszter A. Papp, Trygve B. Leergaard, Evan Calabrese, G. Allan Johnson and Jan G. Bjaalie. The BrainNet Viewer team adapted the mask into the surface described above. The surface is distributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/), the license recorded for the [MRI/DTI source dataset](https://doi.org/10.25493/DTSG-ZBS). Retain the attribution and license when redistributing the mesh and apply the same license to adaptations.

Cite Papp et al., *Waxholm Space atlas of the Sprague Dawley rat brain*, NeuroImage 97 (2014), 374–386, and the same authors' addendum describing the v1.01 coordinate update. [Original paper](https://doi.org/10.1016/j.neuroimage.2014.04.001) · [v1.01 addendum](https://doi.org/10.1016/j.neuroimage.2014.10.017)
