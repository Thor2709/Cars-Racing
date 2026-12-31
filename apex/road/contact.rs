//! Fit each emblem perimeter to the underlying coachwork in millimetres.
//! The caller first selects local panels by material and bounding box.
use std::slice;
type Point = [f64; 3];
type Triangle = [Point; 3];
fn sub(a: Point, b: Point) -> Point {
    [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
}
fn cross(a: Point, b: Point) -> Point {
    [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]
}
fn dot(a: Point, b: Point) -> f64 {
    a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
}

fn project(p: Point, d: Point, panels: &[Triangle]) -> f64 {
    let mut best = f64::INFINITY;
    for &[a, b, c] in panels {
        // Ray from the outside of the plaque into the shell. A small negative
        // range catches intersections with a standing rib or folded panel.
        let (u, v) = (sub(b, a), sub(c, a));
        let h = cross(v, d);
        let den = dot(u, h);
        if den.abs() < 1e-13 {
            continue;
        }
        let k = sub(p, a);
        let s = dot(k, h) / den;
        if !(-1e-7..=1.0000001).contains(&s) {
            continue;
        }
        let r = cross(k, u);
        let t = -dot(d, r) / den;
        if t < -1e-7 || s + t > 1.0000001 {
            continue;
        }
        let l = dot(v, r) / den;
        if l >= -3.0 && l < best && l < 58. {
            best = l;
        }
    }
    best
}
/// # Safety
/// Provide valid pointers to n points, n directions, m triangles, and n
/// writable distances. The four arrays must be contiguous and disjoint.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn offset(
    p: *const Point,
    d: *const Point,
    n: usize,
    g: *const Triangle,
    m: usize,
    out: *mut f64,
) {
    if p.is_null() || d.is_null() || g.is_null() || out.is_null() {
        return;
    }
    let (pos, axis, tri, res) = unsafe {
        (
            slice::from_raw_parts(p, n),
            slice::from_raw_parts(d, n),
            slice::from_raw_parts(g, m),
            slice::from_raw_parts_mut(out, n),
        )
    };
    for (j, t) in res.iter_mut().enumerate() {
        *t = project(pos[j], axis[j], tri);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    const PLATE: Triangle = [[0., 0., 0.], [0., 1., 0.], [1., 0., 0.]];
    #[test]
    fn signed_distance() {
        for k in [-1., 0., 5., 10.] {
            assert_eq!(project([0.3, 0.4, k], [0., 0., 1.], &[PLATE]), k);
            assert_eq!(project([0.25, 0.75, k], [0., 0., 1.], &[PLATE]), k);
        }
        assert!(!project([0.9, 0.9, 1.], [0., 0., 1.], &[PLATE]).is_finite());
        assert!(!project([0.2, 0.4, 0.], [1., 0., 0.], &[PLATE]).is_finite());
    }
    #[test]
    fn first_surface() {
        let other = PLATE.map(|[x, y, _]| [x, y, 1.]);
        for faces in [[PLATE, other], [other, PLATE]] {
            assert_eq!(project([0.3, 0.4, 3.], [0., 0., 1.], &faces), 2.);
        }
    }
}
