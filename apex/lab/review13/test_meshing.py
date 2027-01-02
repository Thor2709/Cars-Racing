"""Independent checks for the photo correspondence and mesh experiments."""
import itertools
import unittest

import cv2
import numpy as np
import shapely

import edgefit
import warp
from recess import registration_loop
from study import describe
from measure_uploads import register
from verify_edges import simulate, arc_case


def rectangle(x=0,y=0,w=180,h=140):
    return np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)


class PhotoTracing(unittest.TestCase):
    def test_marks_order_and_spacing(self):
        raw=[[18,147],[55,30],[55,30],[64,18],[79,17],[145,15],[152,140],[18,147]]
        p,loop,marks,s,angle=edgefit.sample(raw,spacing=4.25)
        self.assertTrue(loop)
        self.assertEqual(len(marks),6)
        self.assertTrue((np.diff(s)>0).all())
        np.testing.assert_allclose(p[marks],edgefit.path(raw)[0])
        self.assertLessEqual(max(np.diff(warp.arc(p))),4.250001)
        self.assertGreater(len(p),4*len(marks))
        self.assertTrue(np.all(np.isin(np.flatnonzero(angle),marks)))
        a,loop,marks,*_=edgefit.sample([[10,16],[44,122]],spacing=12.)
        self.assertFalse(loop)
        self.assertGreaterEqual(len(a),8)
        self.assertEqual(marks[-1],len(a)-1)

    def test_malformed(self):
        for p in ([], [[1,2]], [[0,0],[0,0]], [[2,3],[2,8],[2,3]], [[1,1],[2,np.nan]]):
            with self.assertRaises(ValueError):
                edgefit.path(p)
        with self.assertRaises(ValueError):edgefit.sample(rectangle(),spacing=0.)

    def test_cyclic_solution_agrees_with_enumeration(self):
        cost=np.array([[.1,2.,.7],[.3,2.,.1],[1.,.3,.4],[1.2,1.,.25]])
        states=np.array([[-2.,0.,2.],[-1.,0.,1.9],[-2.,0.,2.],[-2.2,0.,2.5]])
        for loop in (False,True):
            def score(x):
                ids=np.arange(4)
                v=states[ids,list(x)]
                jump=np.diff(np.r_[v,v[0]] if loop else v)
                return cost[ids,list(x)].sum()+.22*(np.sqrt(1+12*jump**2/4)-1).sum()
            expected=min(score(x)for x in itertools.product(range(3),repeat=4))
            result=edgefit._chain(cost,states,rectangle(w=2,h=2),loop,.22)
            self.assertAlmostEqual(score(result),expected)

    def test_recovery_at_unseen_positions(self):
        result=simulate()
        self.assertGreater(result['chord']['p95'],3.)
        self.assertAlmostEqual(result['dense4']['p95'],result['chord']['p95'])
        self.assertLess(result['fit4']['p95'],.28)
        self.assertLess(result['fit8']['maximum'],.4)

    def test_flat_occluded_and_parallel(self):
        field=edgefit.image_field(np.full((80,114,3),130,'uint8'))
        noedge=edgefit.follow(field,[[15,22],[106,22]])
        self.assertFalse(noedge.support.any())
        np.testing.assert_allclose(noedge.seed,noedge.xy)
        field,ends,_=arc_case(.27,3.1,[2,-4],obstruction='bar')
        fit=edgefit.follow(field,ends,spacing=3.4)
        self.assertFalse(fit.support[(fit.station>.4)&(fit.station<.55)].any())
        self.assertTrue(fit.support[(fit.station<.25)|(fit.station>.75)].all())
        # Two equally strong, equally close parallel edges. Preserve the
        # ambiguity flag, even if the smoothness path picked only one.
        img=np.zeros((100,220),'uint8')
        img[47:53]=255
        fit=edgefit.follow(edgefit.image_field(img),[[15,50],[205,50]])
        self.assertFalse(fit.support.any())

    def test_clipped_and_ambiguous_rims(self):
        mask=np.zeros((150,180),'uint8')
        rect=rectangle(18,18,140,100)
        cv2.rectangle(mask,(18,18),(157,117),1,-1)
        p=warp.contour(mask,rect)
        self.assertIsNotNone(p)
        self.assertAlmostEqual(abs(warp.signed_area(p))/14000.,1.,places=2)
        mask[18:118,:20]=1
        self.assertIsNone(warp.contour(mask,rect))
        mask[:]=0
        cv2.rectangle(mask,(18,18),(157,117),1,2)
        self.assertIsNone(warp.contour(mask,rect))

    def test_excluded_and_unsupported(self):
        p=rectangle()
        fit=edgefit.follow(edgefit.image_field(np.zeros((200,220),'uint8')),np.vstack([p,p[0]]))
        row=dict(name='glass',material='Glass',fit=fit,reason=None,gap=0,target=fit.xy+1.5)
        self.assertNotIn('median',describe(row,1.))
        fit.support[1:4]=True
        row['exposed']=np.arange(len(fit.xy))<3
        self.assertEqual(describe(row,1.)['eligible'].sum(),2)
        d=np.zeros(len(fit.xy))
        d[1]=1.21
        row.update(repeat=d,repeats=len(d)*2)
        self.assertEqual(describe(row,1.)['eligible'].sum(),1)
        row['reason']='intersecting parts'
        self.assertNotIn('normal',describe(row,1.))

    def test_repeat_winding_and_seam(self):
        img=np.zeros((150,180),'uint8')
        cv2.rectangle(img,(18,18),(157,117),255,-1)
        field=edgefit.image_field(img)
        raw=np.vstack([rectangle(18,18,140,100),[18.,18.]])
        fit=edgefit.follow(field,raw,spacing=5.3)
        fine=edgefit.repeated_fit(field,raw,spacing=5.3)
        delta,n=edgefit.repeat_distances(fit,fine),len(fine.xy)
        self.assertGreater(n,1.8*len(fit.xy))
        self.assertGreater(np.sum(delta>=0),len(fit.xy)*.9)
        self.assertLess(np.quantile(delta,.95),.1)

    def test_uniform_mirrored_map(self):
        original={'cam':[34,6,1,12,200,300,220],'trace':{'roof':['glass',150,100,180,126]}}
        spec={'key':'test','map':[.5,330,-20,-1],'grid':[400,300],
              'box':[20,30,300,220],'parts':{},'reuse':['roof']}
        crop,cam,traces,old=register(spec,original,[800,600])
        np.testing.assert_allclose(crop,[40,60,600,440])
        np.testing.assert_allclose(cam,[-34,6,-1,12,200,360,180])
        np.testing.assert_allclose(traces['roof'][1],[[470,0],[440,26]])
        with self.assertRaises(ValueError):register(spec,original,[800,610])


class LinkedMesh(unittest.TestCase):
    def test_strict_single_lap(self):
        t=np.arange(183)*np.pi*2/183.
        a=np.c_[np.cos(t)*110,np.sin(t)*50]
        b=np.roll(a,58,axis=0)[::-1]*[1.015,.976]+[4.,1.]
        result=warp.homologous(a,b)
        self.assertTrue(shapely.LinearRing(result).is_simple)
        u=np.unwrap(np.arctan2(*((np.vstack([result,result[0]])-[4.,1.])/[111.65,48.8]).T[::-1]))
        self.assertAlmostEqual(u[-1]-u[0],np.pi*2)
        self.assertTrue((np.diff(u)>0).all())
        self.assertLess(np.max(edgefit.length(result-a)),6.)
        with self.assertRaises(ValueError):warp.homologous(a,np.zeros((3,2)))

    def test_affine_and_protected_edges(self):
        outside=warp.uniform(rectangle(),64)
        lamp=warp.uniform(rectangle(55,70,45,20),26)
        def transform(p):
            return p@np.array([[1.07,.032],[-.126,1.14]])+[.7,16.]
        m=warp.triangulate([(r,transform(r))for r in (outside,lamp)],size=15.)
        self.assertGreater(len(m.photo),m.fixed)
        np.testing.assert_allclose(m.model,transform(m.photo),atol=2.e-10)
        np.testing.assert_allclose(m.jacobian,1.07*1.14+.032*.126,atol=1.e-10)
        self.assertTrue(m.valid.all())
        self.assertAlmostEqual(.5*warp.cell_stats(m.photo,m.faces)[0].sum(),shapely.Polygon(outside).area)
        edges=m.edges()
        self.assertTrue((edges[:,0]<edges[:,1]).all())
        lines=shapely.union_all(shapely.linestrings(m.photo[edges]))
        for r in (outside,lamp):
            self.assertLess(shapely.LinearRing(r).difference(lines.buffer(1.e-7)).length,1.e-6)

    def test_reflections_and_invalid_cells(self):
        shape=rectangle()
        m=warp.triangulate([(shape,shape*[-1,1])])
        self.assertFalse(m.valid.any())
        self.assertEqual(len(m.edges()),0)
        stretched=warp.triangulate([(shape,shape*[8.,1.])])
        self.assertFalse(stretched.valid.any())
        for bad in ([],[(shape[:2],shape[:2])],[(shape,shape[:3])],
                    [(shape,shape[[2,1,3,0]])],[(shape,shape),(shape+30,shape+15)]):
            with self.assertRaises(ValueError):warp.triangulate(bad)

    def test_coarse_core_does_not_intersect_a_long_chord(self):
        # The unconstrained lattice places a point 0.001 px off a long
        # occlusion chord at the left edge of the rear light.
        frame=warp.uniform(rectangle(0,0,192,156),348)
        housing=rectangle(24.001,23,42,104)
        mesh=warp.triangulate([(a,a) for a in (frame,housing)],size=24.)
        free=shapely.points(mesh.photo[mesh.fixed:])
        distances=shapely.distance(shapely.LinearRing(housing),free)
        self.assertGreater(distances.min(),3.)
        np.testing.assert_allclose(mesh.model,mesh.photo,atol=1.e-6)

    def test_plate_selection(self):
        links={}
        def ring(p):
            for i,v in enumerate(p):
                links[tuple(v)]={tuple(p[i-1]),tuple(p[(i+1)%len(p)])}
        ring(rectangle(.11,.14,.19,.05))
        ring(rectangle(-.27,.6,.57,.163))
        lip=registration_loop(links)
        self.assertAlmostEqual(np.ptp(lip[:,0]),.57)
        ring(rectangle(.32,.07,.67,.134))
        with self.assertRaises(ValueError):registration_loop(links)
        links[(0,0)]=set()
        with self.assertRaises(ValueError):registration_loop(links)
