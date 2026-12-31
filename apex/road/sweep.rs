//! Body and wheel interference. Units for the test are mm and radians.
//! The tyre is an axisymmetric convex envelope of the exported tyre mesh.
//! Each support line satisfies u |x| + v hypot(y,z) <= d. The least
//! slack bounds penetration, positive inside. Subdivide the body triangle
//! until a support plane rejects it or the lower and upper bounds agree.
use std::slice;
type V = [f64; 3];
type Tri = [V; 3];
fn plus(a: V, b: V, k: f64) -> V {
    [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k]
}
fn minmax(a: f64, b: f64, c: f64) -> f64 {
    a.min(b).min(c).max(-a.max(b).max(c)).max(0.)
}
fn norm(a: V) -> f64 {
    a[0] * a[0] + a[1] * a[1] + a[2] * a[2]
}
struct Test<'a> {
    planes: &'a [V],
    best: f64,
    margin: f64,
    found: usize,
    point: V,
    node: usize,
    r: f64,
    w: f64,
}
impl Test<'_> {
    fn depth(&self, a: f64, b: f64) -> f64 {
        let mut d = f64::MAX;
        for &[u, v, k] in self.planes {
            d = d.min(k - u * a - v * b);
            if d < self.best {
                break;
            }
        }
        d
    }
    fn pixel(&mut self, p: V) {
        let val = self.depth(p[0].abs(), (p[1] * p[1] + p[2] * p[2]).sqrt());
        if val > self.best {
            self.best = val;
            self.point = p;
            self.found = self.node;
        }
    }
    fn walk(&mut self, t: Tri, level: u32) {
        let [a, b, c] = t;
        let lo = minmax(a[0], b[0], c[0]);
        if lo > self.w - self.best {
            return;
        }
        let y = minmax(a[1], b[1], c[1]);
        let z = minmax(a[2], b[2], c[2]);
        let r2 = y * y + z * z;
        if r2 > (self.r - self.best).powi(2) {
            return;
        }
        let upper = self.depth(lo, r2.sqrt());
        if upper < self.best + self.margin {
            return;
        }
        if level == 0 {
            for x in t {
                self.pixel(x)
            }
            if upper < self.best + self.margin {
                return;
            }
        }
        // Use supporting planes of the circumscribed solid pointing
        // towards the triangle. These apply to every linear combination
        // of its three vertices and tighten the radial lower bound.
        let centre = plus(plus(a, b, 1.), c, 1.);
        let k = (centre[1] * centre[1] + centre[2] * centre[2]).sqrt();
        if k > 0.0001 {
            let y = centre[1] / k;
            let z = centre[2] / k;
            let ra = y * a[1] + z * a[2];
            let rb = y * b[1] + z * b[2];
            let rc = y * c[1] + z * c[2];
            for &[u, v, s] in self.planes {
                let j = u * centre[0].signum();
                let lower = (j * a[0] + v * ra)
                    .min(j * b[0] + v * rb)
                    .min(j * c[0] + v * rc);
                if s - lower < self.best + self.margin {
                    return;
                }
            }
        }
        let mut i = 0;
        let mut dist = -1.;
        for j in 0..3 {
            let q = norm(plus(t[j], t[(j + 1) % 3], -1.));
            if q > dist {
                i = j;
                dist = q
            }
        }
        let a = t[i];
        let b = t[(i + 1) % 3];
        let c = t[(i + 2) % 3];
        let m = plus(a, plus(b, a, -1.), 0.5);
        self.pixel(m);
        if dist <= self.margin.powi(2) {
            return;
        }
        // Longest-edge bisection of a finite triangle converges. Report
        // invalid bounds as a failed test in lieu of a favourable score.
        assert!(level < 65);
        self.walk([a, m, c], level + 1);
        self.walk([m, b, c], level + 1)
    }
}
// Nodes are in pre-order. Transform the node's box conservatively and
// skip the entire subtree only if a support plane separates it from the
// swept tyre. Leaves retain original face numbers for independently
// reproducing the deepest point found in each pose.
type Matrix = [[f64; 4]; 3];
fn transform(m: &Matrix, a: V) -> V {
    m.map(|q| q[0] * a[0] + q[1] * a[1] + q[2] * a[2] + q[3])
}
#[derive(Clone, Copy)]
struct Bounds {
    mid: V,
    span: V,
    first: usize,
    count: usize,
    end: usize,
}
fn bounds(
    vert: &[V],
    tri: &[[u32; 3]],
    indices: &mut [usize],
    boxes: &mut Vec<Bounds>,
    first: usize,
) {
    let mut lower = [f64::INFINITY; 3];
    let mut upper = [f64::NEG_INFINITY; 3];
    for &index in indices.iter() {
        for k in tri[index] {
            let p = vert[k as usize];
            for i in 0..3 {
                lower[i] = lower[i].min(p[i]);
                upper[i] = upper[i].max(p[i]);
            }
        }
    }
    let mid = std::array::from_fn(|i| 0.5 * (lower[i] + upper[i]));
    let span: V = std::array::from_fn(|i| 0.5 * (upper[i] - lower[i]) + 1e-8);
    let axis = (0..3).max_by(|&i, &j| span[i].total_cmp(&span[j])).unwrap();
    let slot = boxes.len();
    let leaf = indices.len() <= 12;
    boxes.push(Bounds {
        mid,
        span,
        first,
        count: if leaf { indices.len() } else { 0 },
        end: 0,
    });
    if !leaf {
        let n = indices.len() / 2;
        let centre = |&k: &usize| {
            tri[k]
                .map(|i| vert[i as usize][axis])
                .into_iter()
                .sum::<f64>()
        };
        indices.select_nth_unstable_by(n, |a, b| {
            centre(a).total_cmp(&centre(b)).then_with(|| a.cmp(b))
        });
        let (l, r) = indices.split_at_mut(n);
        bounds(vert, tri, l, boxes, first);
        bounds(vert, tri, r, boxes, first + n)
    }
    boxes[slot].end = boxes.len();
}
impl Bounds {
    fn outside(self, m: &Matrix, abs: &Matrix, t: &Test) -> bool {
        let c = transform(m, self.mid);
        let d = transform(abs, self.span);
        let a = (c[0].abs() - d[0]).max(0.);
        if a > t.w - t.best {
            return true;
        }
        let y = (c[1].abs() - d[1]).max(0.);
        let z = (c[2].abs() - d[2]).max(0.);
        let r2 = y * y + z * z;
        if r2 > (t.r - t.best).powi(2) {
            return true;
        }
        if t.planes.len() >= 5 {
            let r = r2.sqrt();
            for &[x, y, d] in &t.planes[2..5] {
                if x * a + y * r > d - t.best {
                    return true;
                }
            }
        }
        false
    }
}
#[unsafe(no_mangle)]
pub unsafe extern "C" fn sweep(
    verts: *const V,
    nv: usize,
    faces: *const [u32; 3],
    nt: usize,
    planes: *const V,
    np: usize,
    transforms: *const [[f64; 4]; 3],
    ns: usize,
    floor: f64,
    epsilon: f64,
    results: *mut [f64; 5],
) {
    let v = unsafe { slice::from_raw_parts(verts, nv) };
    let t = unsafe { slice::from_raw_parts(faces, nt) };
    let p = unsafe { slice::from_raw_parts(planes, np) };
    let matrices = unsafe { slice::from_raw_parts(transforms, ns) };
    let out = unsafe { slice::from_raw_parts_mut(results, ns) };
    let mut indices: Vec<usize> = (0..nt).collect();
    let mut tree = Vec::new();
    if !indices.is_empty() {
        bounds(v, t, &mut indices, &mut tree, 0);
    }
    for (pose, m) in matrices.iter().enumerate() {
        let mut scan = Test {
            planes: p,
            best: floor,
            margin: epsilon,
            point: [0.; 3],
            found: nt,
            node: 0,
            r: p[1][2],
            w: p[0][2],
        };
        let abs = m.map(|r| [r[0].abs(), r[1].abs(), r[2].abs(), 0.]);
        let mut cursor = 0;
        while cursor < tree.len() {
            let b = tree[cursor];
            if b.outside(m, &abs, &scan) {
                cursor = b.end;
                continue;
            }
            cursor += 1;
            for &j in &indices[b.first..b.first + b.count] {
                scan.node = j;
                scan.walk(t[j].map(|k| transform(m, v[k as usize])), 0);
            }
        }
        let [x, y, z] = scan.point;
        out[pose] = [scan.best, scan.found as f64, x, y, z];
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    const CYLINDER: [V; 2] = [[1., 0., 2.], [0., 1., 3.]];
    fn depth(t: Tri) -> f64 {
        let mut scan = Test {
            planes: &CYLINDER,
            best: -1.,
            margin: 0.0001,
            point: [0.; 3],
            node: 0,
            found: 1,
            w: 2.,
            r: 3.,
        };
        scan.walk(t, 0);
        scan.best
    }
    #[test]
    fn diameter() {
        assert!((depth([[0., -4., 0.], [0., 8., 2.], [0., -2., -8.]]) - 2.).abs() < 0.001);
    }
    #[test]
    fn across() {
        let t = [[0., -9., 2.1], [0., 5., 2.1], [0., 0., 4.1]];
        assert!((depth(t) - 0.9).abs() < 0.001);
    }
    #[test]
    fn side() {
        let t = [[2.5, -4., 0.], [2.5, 6., 0.], [2.5, 0., 8.]];
        assert!((depth(t) + 0.5).abs() < 0.001);
    }
    #[test]
    fn outside() {
        assert_eq!(depth([[0., 6., 0.], [0., 6., 22.], [0., 8., 8.]]), -1.);
    }
    #[test]
    fn swept_tree_matches_all_faces() {
        // A deterministic spread of body triangles, 45-degree hull cuts,
        // combined steering + roll, and a translating hub. The subdivision
        // tolerance bounds the difference if the face order changes.
        let mut seed = 29982971_u32;
        let mut rand = || {
            seed = seed.wrapping_mul(1664525).wrapping_add(1013904223);
            f64::from(seed) / f64::from(u32::MAX) * 16. - 8.
        };
        let mut points = vec![];
        let mut faces = vec![];
        for j in 0..246 {
            let c = [rand(), rand(), rand()];
            for _ in 0..3 {
                points.push(plus(c, [rand(), rand(), rand()], 0.058));
            }
            faces.push([3 * j, 3 * j + 1, 3 * j + 2]);
        }
        let planes = [
            CYLINDER[0],
            CYLINDER[1],
            [0.707, 0.707, 3.1],
            [0.6, 0.8, 3.39],
            [0.8, 0.6, 3.],
        ];
        let mut matrices = vec![];
        for _ in 0..73 {
            let (a, b) = rand().sin_cos();
            let (c, d) = rand().sin_cos();
            matrices.push([
                [b * d, a, -b * c, rand()],
                [-a * d, b, a * c, rand()],
                [c, 0., d, rand()],
            ]);
        }
        let mut results = vec![[0.; 5]; matrices.len()];
        unsafe {
            sweep(
                points.as_ptr(),
                points.len(),
                faces.as_ptr(),
                faces.len(),
                planes.as_ptr(),
                planes.len(),
                matrices.as_ptr(),
                matrices.len(),
                -1.,
                0.002,
                results.as_mut_ptr(),
            )
        }
        for (m, answer) in matrices.iter().zip(results) {
            let mut direct = Test {
                planes: &planes,
                best: -1.,
                margin: 0.002,
                found: 0,
                node: 0,
                point: [0.; 3],
                r: 3.,
                w: 2.,
            };
            for f in &faces {
                direct.walk(f.map(|i| transform(m, points[i as usize])), 0);
            }
            assert!((answer[0] - direct.best).abs() <= 0.002001);
        }
    }
    #[test]
    fn tangency() {
        assert!(depth([[0., 3., -11.], [0., 3., 11.], [0., 6., 0.]]).abs() < 0.001);
    }
}
