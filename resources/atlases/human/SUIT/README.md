# SUIT human cerebellum

Use [SUIT_pial.nv](SUIT_pial.nv) for the approximate outer cerebellar surface in the adult SUIT template space. Use [SUIT_flatmap.nv](SUIT_flatmap.nv) to display vertex measurements on the unfolded cerebellum. Select the superior view for the flatmap. Its planar coordinates are for display. For anatomical nodes and volume overlays, use the 3D template and data registered to SUIT space.

Both files have 28,935 vertices and 56,588 triangles. The two surfaces share vertex and triangle order, so a SUIT vertex map can be shown on either. For a volume-to-flatmap workflow, use the SUIT projection to generate the matched vertex data. The upstream cut topology and coordinates are preserved.

Source: Jörn Diedrichsen, Maedbh King and Da Zhi, [SUIT cerebellar template surfaces, version 1](https://doi.org/10.5281/zenodo.21971711), from the Diedrichsen Lab. The two input files are `tpl-SUIT_space-SUIT_pial.surf.gii` and `tpl-SUIT_desc-suitpy_flat.surf.gii`. This version of the dataset specifies the [included MIT license](LICENSE-SUIT.txt). Credit the original development team and cite the [SUIT atlas](https://doi.org/10.1016/j.neuroimage.2006.05.056) and the [cerebellar flatmap method](https://doi.org/10.1371/journal.pone.0133402). See the [authors' guide](https://www.diedrichsenlab.org/imaging/suit_flatmap.htm).

| Converted file | Source GIFTI SHA-256 | NV SHA-256 |
| --- | --- | --- |
| `SUIT_pial.nv` | `9096cce11610da68b1f9c4682cbb113f67cfd3a34272b55268a924ec94be196a` | `5cc64fa47731084f393e3733efe76743c2a58d0501bbdcf7f5b623dc0710d517` |
| `SUIT_flatmap.nv` | `d8488577913047da8b0a47c2756f69e9383a4a476c4afc5d19f1f78e3d379e0d` | `3611e24388b1a078dd35c109efc80c8db95c231219e4c36d34cf97ea3ff4fb5a` |
