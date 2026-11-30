# NIMH Macaque Template v2 · symmetric mid-cortical surface

Open [NMT31Sym_midthickness.nv](NMT31Sym_midthickness.nv) as **Surface Mesh** to display both hemispheres of the adult rhesus macaque cortex. This is the mid-cortical surface of the symmetric NIMH Macaque Template v2 (NMT31Sym), built from MRI scans of 31 adult rhesus macaques. Use overlays already aligned to this template. The NMT stereotaxic frame uses millimetres and ear-bar zero as its origin. [AFNI template documentation](https://afni.nimh.nih.gov/pub/dist/doc/htmldoc/nonhuman/macaque_tempatl/template_nmtv2.html)

The NV contains 81,924 vertices and 163,840 triangles. Rows 1–40,962 hold the left hemisphere and rows 40,963–81,924 the right, in the original CIVET-Macaque vertex order within each hemisphere. A vertex map must follow the same order. Both upstream GIFTI point sets have identity coordinate transforms. Conversion preserves the stored coordinates, triangle order and winding; the right-side face indices are offset to index the combined vertex array.

## Source and attribution

The [TemplateFlow NMT31Sym dataset](https://github.com/templateflow/tpl-NMT31Sym/tree/c385b524b0f7564315f8e2112c6388b0d138ea96) provides the original [left GIFTI](https://templateflow.s3.amazonaws.com/tpl-NMT31Sym/tpl-NMT31Sym_hemi-L_midthickness.surf.gii) and [right GIFTI](https://templateflow.s3.amazonaws.com/tpl-NMT31Sym/tpl-NMT31Sym_hemi-R_midthickness.surf.gii). The [upstream notice](LICENSE-NMT31Sym.txt) identifies the original NIMH data as a United States Government Work and the TemplateFlow derivative as CC0 1.0. Credit the NMT authors and cite [Jung et al., *NeuroImage* (2021)](https://doi.org/10.1016/j.neuroimage.2021.117997). The authors generated the cortical surfaces with [CIVET-Macaque, Lepage et al., *NeuroImage* (2021)](https://doi.org/10.1016/j.neuroimage.2020.117622).

| File | SHA-256 |
| --- | --- |
| tpl-NMT31Sym_hemi-L_midthickness.surf.gii | `b5af15c90bf45a260ea55b5ed2bb910e1fd9783ca0eee7bd12a84730b47a3bbd` |
| tpl-NMT31Sym_hemi-R_midthickness.surf.gii | `f24a9968aefe10d65516b6ba5cce3c8cd1651ad8b71a6e3a260405df5fd60182` |
| NMT31Sym_midthickness.nv | `fcdecab17e18c4a6949e19027b99017fc1ce769e25d5a8c7b10443ef4a75e554` |
