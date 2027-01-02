"""Regression checks for dense fitting, cached photo evidence and cropped rerenders."""
import os
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless
from unittest.mock import patch

import numpy as np
import edgefit
import evidence
import native13
import trace
import warp


class FastReview(TestCase):
    @skipUnless(native13.NATIVE, "Build fast.so for parity checks")
    def test_cost_and_seam_parity(self):
        rng=np.random.default_rng(21)
        for count,states in [(9,4),(38,7),(87,9)]:
            path=np.cumsum(rng.standard_normal((count,2)),axis=0)
            shifts=rng.standard_normal((count,states))
            for cost in (np.zeros_like(shifts),rng.uniform(size=shifts.shape)):
                for closed in (True,False):
                    result=edgefit._chain(cost,shifts,path,closed,.23)
                    with patch.object(native13,'NATIVE',None):
                        control=edgefit._chain(cost,shifts,path,closed,.23)
                    np.testing.assert_array_equal(result,control)

    @skipUnless(native13.NATIVE, "Build fast.so for parity checks")
    def test_rim_parity(self):
        def oval(n):
            t=np.arange(n)*np.pi*2/n
            return np.stack([51*np.cos(t)+3*np.sin(4*t),23*np.sin(t)],axis=1)
        a=oval(77)
        for b in (np.roll(oval(101),5,axis=0)+[2.,-.7],oval(161)[::-1]+[.23,2.]):
            result=warp.homologous(a,b)
            with patch.object(native13,'NATIVE',None):
                expected=warp.homologous(a,b)
            np.testing.assert_array_equal(result,expected)

    def test_evidence_uses_marks_pixels_and_settings(self):
        image=np.zeros((50,48,3),dtype='uint8')
        image[23:]=255
        xy=np.array([[6.,23.],[20.,22.],[43.,23.]])
        marks=[('glass',xy)]
        opts={'spacing':3.}
        calls=[]
        def fit():
            calls.append(1)
            field=edgefit.image_field(image)
            coarse=edgefit.follow(field,xy,**opts)
            fine=edgefit.repeated_fit(field,xy,**opts)
            return [(coarse,(edgefit.repeat_distances(coarse,fine),len(fine.xy)))]
        with TemporaryDirectory() as cache,patch.dict(os.environ,APEX_REVIEW_CACHE=cache):
            def get():return evidence.get(image,marks,opts,fit)[0]
            original,repeat=get()
            reused,check=get()
            self.assertEqual(len(calls),1)
            for key in vars(original):
                np.testing.assert_array_equal(getattr(original,key),getattr(reused,key))
            np.testing.assert_array_equal(repeat[0],check[0])
            self.assertEqual(repeat[1],check[1])
            xy[1,1]+=.5
            get()
            image[0,0,1]=1
            get()
            opts['spacing']=2.5
            get()
            self.assertEqual(len(calls),4)
            current=evidence._file(image,marks,opts)
            current.write_bytes(b'bad cache')
            get()
            get()
            self.assertEqual(len(calls),5)

    def test_raster_origin(self):
        p=np.float32([[-1,0,0],[1,0,.6],[.4,1.4,.12],[-1,1.,0.]])
        m=[('Shell',{'name':'body'},p,np.ones_like(p),np.ones((4,1),'f'),
            np.uint32([[0,1,2],[2,3,0]]))]
        box=[4,6,156,96]
        for cam in ([0.,1.,0.,7.,324.,80.,50.],[8.,.2,3.,7.,324.,80.,50.,73.,45.]):
            for ss in (1,2,4):
                full,groups,mats=trace.raster(m,cam,box,ss)
                part,parts,materials=trace.raster(m,cam,box,ss,window=[37,9,83,69])
                self.assertTrue(np.any(part[:,:,1]))
                self.assertEqual(groups,parts)
                np.testing.assert_array_equal(mats,materials)
                np.testing.assert_array_equal(full[9*ss:78*ss,37*ss:120*ss],part)
        with self.assertRaises(ValueError):
            trace.raster(m,cam,box,2,window=[37,9,180,69])
