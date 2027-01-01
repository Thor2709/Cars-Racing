//! Triangle crossings between a hinged assembly and a fixed surface.
//! Intended for measured, nondegenerate meshes in mm. Test both plane
//! normals, edge cross-products and the coplanar edge directions.
type V = [f64; 3];
type Tri = [V; 3];
fn dot(a: V, b: V) -> f64 {
    a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
}
fn sub(a: V, b: V) -> V {
    [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
}
fn cross(a: V, b: V) -> V {
    [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]
}
fn separated(a: &Tri, b: &Tri, n: V) -> bool {
    let bounds = |t: &Tri| {
        let [u, v, w] = t.map(|q| dot(q, n));
        (u.min(v).min(w), u.max(v).max(w))
    };
    let (a0, a1) = bounds(a);
    let (b0, b1) = bounds(b);
    a0 > b1 + 1e-9 || b0 > a1 + 1e-9
}
fn crossing(a: &Tri, b: &Tri) -> bool {
    let edges = |t: &Tri| [sub(t[1], t[0]), sub(t[2], t[1]), sub(t[0], t[2])];
    let e = edges(a);
    let f = edges(b);
    let n = cross(e[0], e[1]);
    let m = cross(f[0], f[1]);
    if separated(a, b, n) || separated(a, b, m) {
        return false;
    }
    for g in e {
        for h in f {
            if separated(a, b, cross(g, h)) {
                return false;
            }
        }
        if separated(a, b, cross(g, n)) {
            return false;
        }
    }
    f.iter().all(|&h| !separated(a, b, cross(h, m)))
}
#[derive(Clone, Copy)]
struct Bounds(V, V);
impl Bounds {
    fn new(t: &Tri) -> Self {
        let lo = std::array::from_fn(|i| t[0][i].min(t[1][i]).min(t[2][i]));
        let hi = std::array::from_fn(|i| t[0][i].max(t[1][i]).max(t[2][i]));
        Self(lo, hi)
    }
    fn include(&mut self, q: Self) {
        for i in 0..3 {
            self.0[i] = self.0[i].min(q.0[i]);
            self.1[i] = self.1[i].max(q.1[i]);
        }
    }
    fn overlaps(&self, q: &Self) -> bool {
        (0..3).all(|i| self.0[i] <= q.1[i] && q.0[i] <= self.1[i])
    }
}
struct Node {
    bounds: Bounds,
    start: usize,
    end: usize,
    next: usize,
}
fn build(tree: &mut Vec<Node>, idx: &mut [usize], boxes: &[Bounds], start: usize) {
    let mut bounds = boxes[idx[0]];
    for &i in idx.iter() {
        bounds.include(boxes[i])
    }
    let slot = tree.len();
    tree.push(Node {
        bounds,
        start,
        end: start + idx.len(),
        next: 0,
    });
    if idx.len() > 8 {
        let delta = sub(bounds.1, bounds.0);
        let k = (0..3)
            .max_by(|&i, &j| delta[i].total_cmp(&delta[j]))
            .unwrap();
        let key = |i: usize| boxes[i].0[k] + boxes[i].1[k];
        let mid = idx.len() / 2;
        idx.select_nth_unstable_by(mid, |&i, &j| key(i).total_cmp(&key(j)));
        build(tree, &mut idx[..mid], boxes, start);
        build(tree, &mut idx[mid..], boxes, start + mid);
    }
    tree[slot].next = tree.len();
}
/// # Safety
/// Input arrays must reference `n` and `m` finite triangles. `out` is
/// an exclusive array with capacity for m signed 32-bit indices.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn check(
    fixed: *const Tri,
    n: usize,
    moving: *const Tri,
    m: usize,
    out: *mut i32,
) {
    if m == 0 {
        return;
    }
    let result = unsafe { std::slice::from_raw_parts_mut(out, m) };
    result.fill(-1);
    if n == 0 {
        return;
    }
    let panel = unsafe { std::slice::from_raw_parts(fixed, n) };
    let obj = unsafe { std::slice::from_raw_parts(moving, m) };
    let bb = panel.iter().map(Bounds::new).collect::<Vec<_>>();
    let mut tree = Vec::new();
    let mut ids = (0..n).collect::<Vec<_>>();
    build(&mut tree, &mut ids, &bb, 0);
    for (j, mobile) in obj.iter().enumerate() {
        let b = Bounds::new(mobile);
        let mut i = 0;
        'search: while i < tree.len() {
            let q = &tree[i];
            if !q.bounds.overlaps(&b) {
                i = q.next;
                continue;
            }
            if q.next == i + 1 {
                for &k in &ids[q.start..q.end] {
                    if b.overlaps(&bb[k]) && crossing(&panel[k], mobile) {
                        result[j] = k as i32;
                        break 'search;
                    }
                }
            }
            i += 1;
        }
    }
}
#[cfg(test)]
mod test {
    use super::*;
    #[test]
    fn check_cases() {
        let a = [[0., 0., 0.], [2., 0., 0.], [0., 2., 0.]];
        let b = [[1., 0.5, -1.], [1., 0.5, 1.], [0., 0., 1.]];
        let c = [[1.5, 1.5, 0.], [1.5, 0.9, 0.], [2., 2., 0.]];
        assert!(crossing(&a, &b) && crossing(&b, &a) && crossing(&a, &a));
        assert!(!crossing(&a, &c) && !crossing(&c, &a));
        let mut d = [a; 31];
        d[0] = c;
        let mut out = [-2; 2];
        unsafe { check(d.as_ptr(), d.len(), [b, c].as_ptr(), 2, out.as_mut_ptr()) }
        assert!(out[0] > 0);
        assert_eq!(out[1], 0);
    }
}
