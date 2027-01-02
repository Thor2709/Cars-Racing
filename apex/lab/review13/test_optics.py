"""Physical camera and evidence controls independent of the vehicle scorer."""
import copy
import json
import unittest

import cv2
import numpy as np

import camera
import details
import edgefit
import features
import historical
import manual
import optics
from measure_uploads import register
from trace import raster


def synthetic(translation=(0.,0.)):
    rng=np.random.default_rng(245)
    points=rng.uniform([-.9,-.57,-2.2],[.9,.8,2.2],(50,3))
    shift=np.asarray(translation)
    cam=np.float64([27.5,6.9,-2.4,8.28,188.,419.,285.,481.,264.])
    cam[5:7]+=shift;cam[7:]+=shift
    f=cam[3]*cam[4]
    K=np.float64([[f,0,cam[7]],[0,f,cam[8]],[0,0,1.]])
    R=camera.view(cam)
    R[2]*=-1
    t=np.r_[(cam[5:7]-cam[7:9])/cam[4],cam[3]]
    xy=cv2.projectPoints(points,cv2.Rodrigues(R)[0],t,K,None)[0][:,0,:]
    data=dict(start=[29.,5.,-1.,9.,202.,397.+shift[0],290.+shift[1]],axis=2070.,
              prior=[5,5,3,140,120],grid=[960,540],principal=cam[7:].tolist(),
              anchors={str(i):[*(p[::-1]*1000+[2070.,650.,0.]),*q,1.1]
                       for i,(p,q) in enumerate(zip(points,xy))})
    return points,xy,cam,data


class Optics(unittest.TestCase):
    def test_focal_crop_and_distance(self):
        p,goal,cam,spec=synthetic((87.,-26.))
        np.testing.assert_allclose(camera.project(cam,p),goal,atol=1.e-9)
        moved=cam.copy();moved[3]*=1.4
        # Step back with a longer lens, retaining reference-plane scale.
        near=camera.project(cam,p)
        far=camera.project(moved,p)
        self.assertGreater(np.sqrt(np.mean((near-far)**2)),3)
        fixed=cam.copy();fixed[4]*=1.3
        fixed[5:7]=fixed[7:]+1.3*(fixed[5:7]-fixed[7:])
        np.testing.assert_allclose(camera.project(fixed,p)-cam[7:],1.3*(near-cam[7:]),atol=1.e-9)
        self.assertFalse(np.allclose(far,near))

    def test_recovery_from_off_axis_points(self):
        p,xy,cam,spec=synthetic()
        spec['anchors']['7'][3:5]=[178,54]
        fit=optics.Profile(spec,holdout:=('32','14','41')).profile()
        self.assertLess(abs(fit.f/(cam[3]*cam[4])-1),.01)
        self.assertLess(np.max(np.linalg.norm(camera.project(fit.cam,p)-xy,axis=1)),.7)
        altered=copy.deepcopy(spec)
        for k in holdout:altered['anchors'][k][3:5]=[1.,1.]
        new=optics.Profile(altered,holdout).profile()
        np.testing.assert_allclose(fit.cam,new.cam,atol=1.e-8)
        p2,xy2,cam2,s2=synthetic((38.,-15.))
        s2['anchors']['7'][3:5]=[216.,39.]
        shifted=optics.Profile(s2,holdout).profile()
        np.testing.assert_allclose(camera.project(shifted.cam,p)-[38.,-15.],
                                   camera.project(fit.cam,p),atol=.002)

    def test_raster_on_asymmetric_frustum(self):
        # Compare a projected triangle against a pixel-centre inside test.
        p=np.float32([[-.38,-.18,.23],[.03,.36,.41],[.39,-.10,-.38]])
        cam=[17.,-3.,1.1,4.2,151.,133.,70.,186.,103.]
        goal=camera.project(cam,p)-[20.,10.]
        mat=dict(name='Paint',pbrMetallicRoughness=dict(
            baseColorFactor=[1.,1.,1.,1.],roughnessFactor=.3,metallicFactor=.2))
        mesh=[('Shell',mat,p+np.float32([0.,.65,0.]),np.zeros_like(p),np.ones((3,1),'f'),np.uint32([[0,1,2]]))]
        img,_,_=raster(mesh,cam,[20,10,248,182],2)
        xy=np.mgrid[:364,:496][::-1].transpose(1,2,0)/2+.25
        bary=(xy-goal[0])@np.linalg.inv(goal[1:]-goal[0])
        inside=(bary.min(2)>0)&(bary.sum(2)<1)
        self.assertLess(np.count_nonzero(inside!=(img[:,:,1]>0)),6)

    def test_known_held_landmarks(self):
        s=optics.load()['14']
        obs=optics.Profile(s,s['hold'])
        fitted=obs.profile()
        self.assertTrue(1490<fitted.f<1580)
        for name,flag in zip(obs.names,obs.train):
            if 'mirror' in name or 'roof' in name: self.assertFalse(flag)
        self.assertGreater(obs.at(1000).cost,fitted.cost+4)

    def test_exact_size_map_with_principal_point(self):
        cam=[11,0,0,15,240,440,220,507,307]
        spec=dict(grid=[640,480],box=[5,9,440,264],camera=cam,map=[1,0,0],key='A',parts={})
        box,c,_,_=register(spec,{'cam':[0]*7,'trace':{}},[1280,960])
        self.assertEqual(box,[10,18,880,528])
        self.assertEqual(c,cam[:4]+[x*2 for x in cam[4:]])

    def test_frozen_review_cameras_and_exclusions(self):
        uploads=json.loads((camera.HERE/'uploads.json').read_text())
        for key,spec in optics.load().items():
            held=spec.get('reviewHold',spec['hold'])
            fit=optics.Profile(spec,held)
            result=fit.profile()
            np.testing.assert_allclose(result.cam,uploads[key]['camera'],atol=.002,rtol=.0001)
            if key=='14':
                self.assertTrue({'left cap','right cap','left mirror','right mirror'}<=set(held))
                self.assertNotIn('roof',held)
            if key=='16':
                self.assertTrue({'wiper','left jet','right sensor'}<=set(held))


class Evidence(unittest.TestCase):
    def test_role_and_source_grids(self):
        actual={file.stem for file in features.FOLDER.glob('[0-9]*.txt')}
        self.assertEqual(actual,set(manual.VIEWS))
        count=0
        for key,view in manual.VIEWS.items():
            size,curves=features.read(key)
            count+=len(curves)
            self.assertGreater(len(curves),15)
            for curve in curves:
                if curve.ellipse:self.assertEqual(curve.marks,0)
                self.assertIn(curve.kind,features.CODES)
            if view.get('frame'):
                l,t,w,h=view['frame']
                self.assertTrue(l+size[0]<=w and t+size[1]<=h)
            if key in ('12','13p3','14alt','20'):self.assertTrue(view['exclude'])
        self.assertGreater(count,1400)

    def test_manual_interpolation_is_not_a_measurement(self):
        pts=np.float64([[10.,34.],[89.,21.],[200.,15.]])
        curve=features.Feature('pillar','s',pts)
        result=details.inspect([curve],None,None,1.)[0]
        self.assertFalse(result['measured'].any())
        self.assertNotIn('p95',result)
        self.assertEqual(result['anchors'],3)
        self.assertGreater(len(result['source']),45)
        np.testing.assert_allclose(result['source'][result['original']],pts)
        a,b=features.read('77c')
        clean=copy.deepcopy(manual.VIEWS['77c'])
        for k in range(2):manual.spec(manual.VIEWS['77c'],a)
        self.assertEqual(clean,manual.VIEWS['77c'])

    def test_reject_alternatives_and_ignore_bbox(self):
        shared=dict(study='measure',size=[400,200],lines=[['part bounds',[[1,1],[1,4],[3,4],[3,1],[1,1]]]])
        correct=dict(study='camera',size=[400,200],camera=list(range(9)))
        wrong=dict(study='camera',size=[401,200],camera=list(range(9)))
        historical.assemble([dict(views=[shared,wrong])])
        self.assertNotIn('camera',shared)
        historical.assemble([dict(views=[shared,wrong,correct])])
        self.assertEqual(shared['camera'],correct['camera'])
        self.assertFalse(historical.expand(shared))

    def test_material_visibility_partial_edges(self):
        frame=np.zeros((200,300,6),'f')
        frame[56:100,40:200,1]=1
        frame[56:100,121:150,1]=2
        groups=[('','background'),('Shell','Silvered'),('Shell','Paint')]
        edges=details.Edges(frame,groups,1,1)
        p=np.float64([[45.,56.],[190.,56.]])
        spec=features.Feature('trim','m',p)
        part=details.inspect([spec],edges,None,1.)[0]
        self.assertEqual(part['reason'],'Partial edge')
        self.assertNotIn('median',part)
        self.assertGreater(len(part['strokes']),1)
        self.assertFalse(any(min(q[:,0])<119 and max(q[:,0])>154 for q in part['strokes']))
        bad=details.inspect([features.Feature('lens','l',p)],edges,None,1.)[0]
        self.assertEqual(len(bad['strokes']),0)


if __name__=='__main__':unittest.main()
