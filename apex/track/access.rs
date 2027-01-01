//! Bake diffuse sky access and solar visibility on the actual game architecture.
//! The triangles are the same double-sided quads as the Three.js mesh batches.
//! No graphics API, random seeds, external crates or device-specific BVH needed.
use std::{
    env, fs,
    ops::{Add, Mul, Sub},
};
#[derive(Clone, Copy, Debug, Default)]
struct V(f32, f32, f32);
impl V {
    fn at(self, i: usize) -> f32 {
        match i {
            0 => self.0,
            1 => self.1,
            _ => self.2,
        }
    }
    fn dot(self, b: Self) -> f32 {
        self.0 * b.0 + self.1 * b.1 + self.2 * b.2
    }
    fn cross(self, b: Self) -> Self {
        V(
            self.1 * b.2 - self.2 * b.1,
            self.2 * b.0 - self.0 * b.2,
            self.0 * b.1 - self.1 * b.0,
        )
    }
    fn length(self) -> f32 {
        self.dot(self).sqrt()
    }
    fn unit(self) -> Self {
        self * (1. / self.length().max(1e-9))
    }
    fn inv(self) -> Self {
        let i = |a: f32| if a.abs() < 1e-12 { 1e15 } else { 1. / a };
        V(i(self.0), i(self.1), i(self.2))
    }
    fn min(self, q: Self) -> Self {
        V(self.0.min(q.0), self.1.min(q.1), self.2.min(q.2))
    }
    fn max(self, q: Self) -> Self {
        V(self.0.max(q.0), self.1.max(q.1), self.2.max(q.2))
    }
}
impl Add for V {
    type Output = V;
    fn add(self, b: V) -> V {
        V(self.0 + b.0, self.1 + b.1, self.2 + b.2)
    }
}
impl Sub for V {
    type Output = V;
    fn sub(self, b: V) -> V {
        V(self.0 - b.0, self.1 - b.1, self.2 - b.2)
    }
}
impl Mul<f32> for V {
    type Output = V;
    fn mul(self, b: f32) -> V {
        V(self.0 * b, self.1 * b, self.2 * b)
    }
}
impl Mul for V {
    type Output = V;
    fn mul(self, b: V) -> V {
        V(self.0 * b.0, self.1 * b.1, self.2 * b.2)
    }
}

#[derive(Clone, Copy, Debug)]
struct Tri {
    o: V,
    u: V,
    v: V,
    face: usize,
}
impl Tri {
    fn center(self) -> V {
        self.o + (self.u + self.v) * (1. / 3.)
    }
    fn distance(&self, p: V, r: V, limit: f32) -> f32 {
        let h = r.cross(self.v);
        let det = self.u.dot(h);
        if det.abs() < 1e-9 {
            return limit;
        }
        let w = p - self.o;
        let a = w.dot(h) / det;
        if !(0. ..=1.).contains(&a) {
            return limit;
        }
        let k = w.cross(self.u);
        let b = r.dot(k) / det;
        if b < 0. || a + b > 1. {
            return limit;
        }
        let t = self.v.dot(k) / det;
        if t > 0.009 && t < limit {
            t
        } else {
            limit
        }
    }
}
// Preorder traversal with an explicit escape index for each subtree.
struct Node {
    lo: V,
    hi: V,
    next: usize,
    start: usize,
    end: usize,
}
fn tree(b: &mut Vec<Node>, v: &mut [Tri], start: usize) {
    let mut lo = V(1e6, 1e6, 1e6);
    let mut hi = lo * (-1.);
    for &t in v.iter() {
        let (a, d, e) = (t.o, t.o + t.u, t.o + t.v);
        lo = lo.min(a).min(d).min(e);
        hi = hi.max(a).max(d).max(e);
    }
    let id = b.len();
    b.push(Node {
        lo,
        hi,
        next: 0,
        start,
        end: start,
    });
    if v.len() <= 6 {
        b[id].end += v.len();
    } else {
        let span = hi - lo;
        let i = if span.0 >= span.1.max(span.2) {
            0
        } else if span.1 >= span.2 {
            1
        } else {
            2
        };
        let mid = v.len() / 2;
        v.select_nth_unstable_by(mid, |a, b| a.center().at(i).total_cmp(&b.center().at(i)));
        tree(b, &mut v[..mid], start);
        tree(b, &mut v[mid..], start + mid);
    }
    b[id].next = b.len();
}
struct World {
    nodes: Vec<Node>,
    tri: Vec<Tri>,
}
impl World {
    fn new(q: &[[V; 4]]) -> Self {
        let mut tri = Vec::new();
        for (face, &[o, x, y, z]) in q.iter().enumerate() {
            for (u, v) in [(x - o, y - o), (y - o, z - o)] {
                if u.cross(v).length() > 1e-6 {
                    tri.push(Tri { o, u, v, face });
                }
            }
        }
        let mut nodes = Vec::new();
        tree(&mut nodes, &mut tri, 0);
        Self { nodes, tri }
    }
    fn nearest(&self, id: usize, p: V, r: V, max: f32, any: bool) -> f32 {
        let inv = r.inv();
        let mut limit = max;
        let mut at = 0;
        while at < self.nodes.len() {
            let n = &self.nodes[at];
            let a = (n.lo - p) * inv;
            let b = (n.hi - p) * inv;
            let lo = a.min(b);
            let hi = a.max(b);
            if 0f32.max(lo.0).max(lo.1).max(lo.2) > limit.min(hi.0).min(hi.1).min(hi.2) {
                at = n.next;
                continue;
            }
            for t in &self.tri[n.start..n.end] {
                if t.face != id {
                    limit = t.distance(p, r, limit);
                }
            }
            if any && limit < max {
                break;
            }
            at += 1;
        }
        limit
    }
}
fn sky() -> [V; 24] {
    std::array::from_fn(|i| {
        let up = (i as f32 + 0.5) / 24.;
        let t = i as f32 * 2.3999631;
        let l = (1. - up * up).sqrt();
        V(t.cos() * l, up, t.sin() * l)
    })
}
fn evaluate(w: &World, id: usize, p: V, n: V, dirs: &[V], rays: &[V]) -> [u8; 4] {
    // Use the sky-facing side to avoid treating a wall or the roof's own
    // thickness as an obstruction in front of its external skin.
    let mut weights = 0.;
    let mut open = 0.;
    for &r in dirs {
        let side = if r.dot(n) > 0. { n } else { n * (-1.) };
        let k = 0.21 + side.dot(r) * 0.79;
        let d = w.nearest(id, p + side * 0.004, r, 31., false);
        let f = 1. - (1. - d / 31.).max(0.) / (1. + d * 0.122);
        weights += k;
        open += k * f;
    }
    let mut out = [
        ((open / weights).clamp(0., 1.) * 255.).round() as u8,
        255,
        255,
        255,
    ];
    for (j, &r) in rays.iter().enumerate() {
        let side = if r.dot(n) > 0. { n } else { n * (-1.) };
        if w.nearest(id, p + side * 0.012, r, 460., true) < 460. {
            out[1 + j] = 0;
        }
    }
    out
}
fn shade(w: &World, id: usize, q: [V; 4], dirs: &[V], rays: &[V]) -> [[u8; 4]; 4] {
    let [a, b, c, d] = q;
    let n = (c - a).cross(d - b).unit();
    let u = ((b - a).length() + (c - d).length()) * 0.5;
    let v = ((c - b).length() + (d - a).length()) * 0.5;
    let du = if u < 0.78 {
        0.5
    } else {
        (0.045 / u).max(0.086)
    };
    let dv = if v < 0.78 {
        0.5
    } else {
        (0.045 / v).max(0.086)
    };
    let mut result = [[255u8; 4]; 4];
    for (j, (i, k)) in [(du, dv), (1. - du, dv), (1. - du, 1. - dv), (du, 1. - dv)]
        .into_iter()
        .enumerate()
    {
        if du == 0.5 && (j == 1 || j == 3) {
            result[j] = result[j - 1];
            continue;
        }
        if dv == 0.5 && j > 1 {
            result[j] = result[3 - j];
            continue;
        }
        let p = (a * (1. - i) + b * i) * (1. - k) + (d * (1. - i) + c * i) * k;
        result[j] = evaluate(w, id, p, n, dirs, rays);
    }
    result
}
fn main() {
    let args: Vec<_> = env::args().collect();
    let data = fs::read(&args[1]).unwrap();
    let mut vectors = Vec::new();
    for p in data.chunks_exact(12) {
        let v = |i| f32::from_le_bytes(p[i..i + 4].try_into().unwrap());
        vectors.push(V(v(0), v(4), v(8)));
    }
    let rays = &vectors[..3];
    let mut faces = Vec::new();
    for p in vectors[3..].chunks_exact(4) {
        faces.push([p[0], p[1], p[2], p[3]]);
    }
    assert_eq!(faces.len() * 48 + 36, data.len());
    let w = World::new(&faces);
    let dirs = sky();
    let mut results = vec![[[255u8; 4]; 4]; faces.len()];
    let chunk = 256;
    let workers = std::thread::available_parallelism()
        .map_or(2, |n| n.get())
        .min(3);
    let cursor = std::sync::atomic::AtomicUsize::new(0);
    std::thread::scope(|s| {
        let mut outputs = Vec::new();
        for _ in 0..workers {
            outputs.push(s.spawn(|| {
                let mut groups = Vec::new();
                loop {
                    let start = cursor.fetch_add(chunk, std::sync::atomic::Ordering::Relaxed);
                    if start >= faces.len() {
                        break;
                    }
                    let cache = (start..faces.len().min(start + chunk))
                        .map(|i| shade(&w, i, faces[i], &dirs, rays))
                        .collect::<Vec<_>>();
                    groups.push((start, cache));
                }
                groups
            }));
        }
        for handle in outputs.drain(..) {
            for (at, cache) in handle.join().unwrap() {
                results[at..at + cache.len()].copy_from_slice(&cache);
            }
        }
    });
    let raw = results.into_iter().flatten().flatten().collect::<Vec<_>>();
    println!(
        "{} faces, {} nodes, {} bytes",
        faces.len(),
        w.nodes.len(),
        raw.len()
    );
    fs::write(&args[2], raw).unwrap();
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn light_above_and_below_a_roof() {
        let quad = |y| [V(-4., y, -4.), V(4., y, -4.), V(4., y, 4.), V(-4., y, 4.)];
        let w = World::new(&[quad(0.), quad(2.)]);
        let up = V(0., 1., 0.);
        let rays = [up, V(1., 0.1, 0.).unit(), V(-1., 0.1, 0.).unit()];
        let a = evaluate(&w, 0, V(0., 0., 0.), up, &sky(), &rays);
        let b = evaluate(&w, 1, V(0., 2., 0.), up, &sky(), &rays);
        assert_eq!(&a[1..], &[0, 255, 255]);
        assert!(a[0] < 185);
        assert_eq!(b, [255, 255, 255, 255]);
    }
    #[test]
    fn bvh_matches_all_triangles() {
        let faces = (0..48)
            .map(|i| {
                let x = (i % 6) as f32 - 3.;
                let y = (i / 6) as f32 * 0.362;
                let a = V(x, y, y * 0.28);
                [
                    a,
                    a + V(0.67, 0., 0.),
                    a + V(0.67, 0., 1.07),
                    a + V(0., 0., 1.07),
                ]
            })
            .collect::<Vec<_>>();
        let w = World::new(&faces);
        for &r in &sky() {
            for j in 0..288 {
                let p = V(j as f32 * 0.01 - 2., -0.1, 0.829);
                let d = w.tri.iter().fold(20., |d, t| t.distance(p, r, d));
                let got = w.nearest(999, p, r, 20., false);
                assert!((got - d).abs() < 0.00001);
            }
        }
    }
}
