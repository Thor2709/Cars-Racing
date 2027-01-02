"""Small offline controls. Run with python -m unittest discover lab/review13."""
import unittest
from pathlib import Path
import json
import cv2
import numpy as np
import camera
import match
from inspect_car import changes
from trace import line, component


class Review(unittest.TestCase):
    def test_crop_roll_and_outlier(self):
        camera.test()

    def test_reference_match(self):
        # Synthetic features in native panel coordinates and an independently
        # drawn larger exposure. No reference photograph is required.
        rng=np.random.default_rng(802)
        marks=rng.integers([16,17,4,65],[394,212,11,255],size=(180,4))
        def field(k):
            a=np.zeros((228*k,410*k),np.uint8)
            for x,y,z,c in marks:
                cv2.circle(a,(int(k*x),int(k*y)),int(k*z),int(c),-1,cv2.LINE_AA)
            return a
        base=np.zeros((300,905),np.uint8)
        base[29:257,18:428]=field(1)
        trial=field(2)
        m=match.match(base,trial,[18,29,410,228])
        self.assertAlmostEqual(m['sourcePxPerPanelPx'],2,delta=.02)
        self.assertTrue(np.allclose(np.float64(m['sourceToPanel'])[:,2],[18,29],atol=.75))
        with self.assertRaises(ValueError):
            match.match(base,trial[:,::-1],[18,29,410,228])

    def test_closed_part_and_missing_part(self):
        mask=np.zeros((80,80),'u1')
        mask[14:58,20:62]=1
        ref=line([20,14,62,14,62,58,20,58,20,14])
        result=component(mask,ref,1)
        self.assertGreater(result[0],.9)
        self.assertLess(result[-1],1)
        self.assertIsNone(component(mask,ref[:-35],1))
        self.assertIsNone(component(1-mask*0,ref,1))

    def test_tradeoff(self):
        ref={'plan':{'hatch':[7.37,9,0,0]},'rear':{'hatch':[4.52,6,0,0]}}
        new={'plan':{'hatch':[5.2,8,0,0]},'rear':{'hatch':[7.22,8,0,0]}}
        self.assertEqual([status for status,_ in changes(ref,new)],['better','check'])

    def test_immutable_cameras(self):
        get=lambda file:json.loads((Path(__file__).parent/file).read_text())
        panels=get('panels.json')
        for k,v in get('poses.json').items():
            self.assertTrue(np.allclose(panels[k]['cam'],camera.solve(v),atol=.001),k)
        self.assertEqual(set(panels),set(get("poses.json"))|{"24-check"})

if __name__=='__main__':
    unittest.main()
