//! Swept axial and radial bounds of wheel and caliper triangles.
//! The x coordinate is the wheel axis in the GLB. Rotation about that
//! axis leaves x and hypot(y,z) invariant. Gaps measured on enclosing
//! rectangles are lower bounds at all angles, including between samples.
use std::slice;
type V = [f64; 3];
type Tri = [V; 3];
#[derive(Debug, Clone, Copy)]
struct Envelope {
    lo: f64,
    hi: f64,
    inner: f64,
    outer: f64,
}
impl Envelope {
    fn from(t: &Tri) -> Self {
        let mut lo = f64::INFINITY;
        let mut hi = -lo;
        let mut rmin = lo;
        let mut rmax: f64 = 0.;
        let mut crosses = [0.; 3];
        for j in 0..3 {
            let [x, y, z] = t[j];
            lo = lo.min(x);
            hi = hi.max(x);
            let [_, b, c] = t[(j + 1) % 3];
            let d = b - y;
            let e = c - z;
            let w = (-(y * d + z * e) / (d * d + e * e).max(1e-29)).clamp(0., 1.);
            let u = y + w * d;
            let v = z + w * e;
            rmin = rmin.min(u * u + v * v);
            rmax = rmax.max(y * y + z * z);
            crosses[j] = y * c - z * b;
        }
        if crosses.iter().all(|&v| v > 0.) || crosses.iter().all(|&v| v < 0.) {
            rmin = 0.;
        }
        Self {
            lo,
            hi,
            inner: rmin.sqrt(),
            outer: rmax.sqrt(),
        }
    }
    fn union(a: Self, b: Self) -> Self {
        Self {
            lo: a.lo.min(b.lo),
            hi: a.hi.max(b.hi),
            inner: a.inner.min(b.inner),
            outer: a.outer.max(b.outer),
        }
    }
    fn min_sq(&self, q: Self) -> f64 {
        let x = (self.lo - q.hi).max(q.lo - self.hi).max(0.);
        let r = (self.inner - q.outer).max(q.inner - self.outer).max(0.);
        x * x + r * r
    }
    fn major(&self) -> f64 {
        (self.hi - self.lo).max(self.outer - self.inner)
    }
}
fn split(t: &Tri) -> [Tri; 2] {
    let mut k = 0;
    let mut max = -1.;
    for j in 0..3 {
        let [x, y, z] = t[j];
        let [a, b, c] = t[(j + 1) % 3];
        let d = (x - a) * (x - a) + (y - b) * (y - b) + (z - c) * (z - c);
        if d > max {
            k = j;
            max = d;
        }
    }
    let p = t[k];
    let q = t[(k + 1) % 3];
    let r = t[(k + 2) % 3];
    let mid = std::array::from_fn(|i| (p[i] + q[i]) * 0.5);
    [[p, mid, r], [mid, q, r]]
}
fn bound(a: &Tri, b: &Tri, e: Envelope, f: Envelope, depth: u8, best: f64) -> f64 {
    let d = e.min_sq(f);
    if d >= best || d > 6.25 || depth == 0 {
        return d;
    }
    if e.major() < f.major() {
        return bound(b, a, f, e, depth, best);
    }
    let [p, q] = split(a);
    let left = bound(&p, b, Envelope::from(&p), f, depth - 1, best);
    if left == 0. {
        return 0.;
    }
    left.min(bound(
        &q,
        b,
        Envelope::from(&q),
        f,
        depth - 1,
        left.min(best),
    ))
}
fn compare(a: &[Tri], b: &[Tri]) -> (f64, usize, usize) {
    let fixed: Vec<_> = b.iter().map(Envelope::from).collect();
    let guard = fixed.iter().copied().reduce(Envelope::union).unwrap();
    let mut result = (f64::INFINITY, 0, 0);
    for (i, t) in a.iter().enumerate() {
        let part = Envelope::from(t);
        if part.min_sq(guard) >= result.0 {
            continue;
        }
        for (j, &other) in fixed.iter().enumerate() {
            if part.min_sq(other) >= result.0 {
                continue;
            }
            let gap = bound(t, &b[j], part, other, 12, result.0);
            if gap < result.0 {
                result = (gap, i, j);
            }
            if result.0 == 0. {
                return result;
            }
        }
    }
    (result.0.sqrt(), result.1, result.2)
}
/// # Safety
/// A and B point to na and nb packed triangles in mm. indices points to
/// an aligned writable pair of usize for the closest pair of input faces.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn clearance(
    a: *const Tri,
    na: usize,
    b: *const Tri,
    nb: usize,
    indices: *mut usize,
) -> f64 {
    if na == 0 || nb == 0 {
        return f64::NAN;
    }
    let (gap, x, y) = compare(unsafe { slice::from_raw_parts(a, na) }, unsafe {
        slice::from_raw_parts(b, nb)
    });
    unsafe {
        indices.write(x);
        indices.add(1).write(y);
    }
    gap
}
#[cfg(test)]
mod tests {
    use super::*;
    fn arc(x: f64, r: f64) -> Tri {
        [[x, r, 0.], [x, r + 5., 1.], [x, r + 1., 2.]]
    }
    #[test]
    fn axial() {
        let (d, _, _) = compare(&[arc(0., 90.)], &[arc(1.2, 90.)]);
        assert!((d - 1.2).abs() < 1e-8);
    }
    #[test]
    fn radial() {
        let a = arc(0., 30.);
        let b = arc(0., 50.);
        let d = compare(&[a], &[b]).0;
        assert!(d > 14.9 && d < 15.);
    }
    #[test]
    fn under_rotation() {
        let t = arc(1., 10.);
        let u = t.map(|[x, y, z]| [x, -z, y]);
        assert_eq!(compare(&[t], &[u]).0, 0.);
    }
    #[test]
    fn encloses_axis() {
        let t = [[3., -5., 2.], [3., 5., 2.], [3., 0., -4.]];
        assert_eq!(Envelope::from(&t).inner, 0.);
    }
    #[test]
    fn intersects_inside_edge() {
        let a = [[22., 45., 4.], [2., 45., 4.], [2., 45., -4.]];
        let b = [[12., 45., 0.], [12., 46., 0.], [12., 46., -1.]];
        assert_eq!(compare(&[a], &[b]).0, 0.);
    }
}
