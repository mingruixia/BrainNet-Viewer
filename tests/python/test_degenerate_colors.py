import unittest
from copy import deepcopy
from pathlib import Path
import tempfile
import numpy as np
from brainnet_viewer.rendering import mapped_colors, mapped_legend, prepare, SceneRenderer
from brainnet_viewer.palettes import palette
from brainnet_viewer.settings import DEFAULTS

class DegenerateColorTests(unittest.TestCase):
    def test_role_endpoints_and_real_single_label(self):
        for c in (-np.finfo(float).max, -2., 0., np.finfo(float).max):
            for role, index in (("node",0),("edge",-1)):
                for limits in ([],[c,c]):
                    color=mapped_colors([c,c],"jet",limits,role=role)
                    np.testing.assert_array_equal(color,np.tile(palette("jet")[index],(2,1)))
                    entry=mapped_legend([c,c],"jet",limits,role=role)
                    self.assertEqual(entry[2],[c,c])
                    self.assertIn("constant",entry[3][0])
                    np.testing.assert_array_equal(entry[1][0],color[0])
    def test_invalid_direct_calls_even_when_empty(self):
        for values,limits in (([],[2,1]),([],[float("nan"),2]),([1,2],[1,1]),
                              ([float("inf")],[]),([1j],[]),([[1]],[]),([],[0,1,2]),
                              ([1],[-np.finfo(float).max,np.finfo(float).max])):
            with self.subTest(values=values,limits=limits),self.assertRaises(ValueError):
                mapped_colors(values,"jet",limits)
        self.assertEqual(mapped_colors([],"jet",[]).shape,(0,3))
        self.assertIsNone(mapped_legend([],"jet",[],role="node"))
    def test_explicit_continuous_and_unchanged_nonconstant(self):
        np.testing.assert_array_equal(mapped_colors([0,1],"jet",[]),palette("jet")[[0,255]])
        for role in ("node","edge"):
            self.assertEqual(mapped_legend([2,2],"jet",[0,4],role=role)[2],[0.,4.])
            self.assertIsNone(mapped_legend([2,2],"jet",[0,4],role=role)[3])
    def test_real_render_export_and_invalid_prepare_protection(self):
        import pyvista as pv
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            node=root/"values.node";node.write_text("0 0 0 2 1 A\n10 0 0 2 1 B\n")
            edge=root/"values.edge";np.savetxt(edge,[[0,-2],[-2,0]])
            settings=deepcopy(DEFAULTS)
            settings["node"].update(color_mode="mapped",label_mode="none")
            settings["edge"].update(color_mode="mapped",mapped_value_mode="absolute")
            settings["image"].update(show_colorbar=True)
            plot=pv.Plotter(off_screen=True,window_size=(900,650))
            renderer=SceneRenderer(plot)
            try:
                renderer.render(prepare({"node":node,"edge":edge},settings))
                self.assertEqual(len(renderer.colorbars),0)
                before=renderer.capture_camera()
                renderer.export(root/"constant.png",900,650,150,False)
                self.assertEqual(renderer.capture_camera(),before)
                self.assertTrue((root/"constant.png").stat().st_size>0)
                bad=deepcopy(settings);bad["node"]["color_limits"]=[1,1]
                with self.assertRaises(ValueError):
                    prepare({"node":node,"edge":edge},bad)
                self.assertEqual(renderer.capture_camera(),before)
            finally:
                renderer.dispose();plot.close()
