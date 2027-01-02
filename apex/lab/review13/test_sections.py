import unittest

import numpy as np

from sections import section


class Sections(unittest.TestCase):
    def setUp(self):
        # Two layers, the upper one has a gable at z=0. Include an
        # edge-on face. Sweep exactly along the diagonal and the peak.
        p=np.array([[x,2-abs(z),z] for z in (-1,0,1) for x in (0,1)],float)
        f=np.array([[0,1,2],[2,1,3],[2,3,4],[3,4,5],[1,1,3]])
        self.tri=np.concatenate([p[f],p[f]*[1,0,1]-[0,4,0]])
        self.n=np.broadcast_to([0.,1.,0.],self.tri.shape)

    def test_crown_and_visible_layer(self):
        result=section(self.tri,self.n,'xzy',.5,-1,1,5)
        np.testing.assert_allclose(result.skin,[1.,1.5,2.,1.5,1.])
        self.assertEqual(result.summary()['mid_mm'],1)
        self.assertEqual(result.summary()['max_step_deg'],0)
        np.testing.assert_allclose(section(self.tri,self.n,'xz-y',.5,-1,1,3).skin,4.)

    def test_gaps(self):
        result=section(self.tri,self.n,'xzy',.5,-2,2,5)
        self.assertEqual(result.summary()['misses'],2)
        self.assertNotIn('mid_mm',result.summary())
        self.assertEqual(section(self.tri,self.n,'xzy',2,-1,1,5).summary()['misses'],5)
        with self.assertRaises(ValueError):
            section(self.tri,self.n,'xxz',1,0,1,4)
