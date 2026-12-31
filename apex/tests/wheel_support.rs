//! Transport measured support margins through the complete set of poses.
//! The envelope has rotational symmetry about the axle. It fits in a
//! 411 mm ball for Sally and Doc, 427 mm for the wider tyres of No. 43. Between poses, a bound on the displacement of any point
//! is the centre displacement plus the chord of the two axle directions
//! times the ball radius. The error margin and coordinates are in metres.
use std::io::{self, Read};

#[derive(Clone, Copy)]
struct Pose {
    center: [f64; 3],
    axis: [f64; 3],
}

fn dist(a: [f64; 3], b: [f64; 3]) -> f64 {
    ((a[0] - b[0]).powi(2) + (a[1] - b[1]).powi(2) + (a[2] - b[2]).powi(2)).sqrt()
}
fn pose(c: [f64; 3], p: &[f64]) -> Pose {
    let (sr, cr) = p[0].sin_cos();
    let (sp, cp) = p[1].sin_cos();
    let (st, ct) = p[4].sin_cos();
    let (si, ci) = p[5].sin_cos();
    let local = |x: f64, y: f64, z: f64| {
        let t = y * cp + z * sp;
        [x * cr + t * sr, t * cr - x * sr, z * cp - y * sp]
    };
    Pose {
        center: local(
            c[0] + p[6],
            c[1] + p[7] + p[2] - p[3] * (1. - cp),
            c[2] + p[3] * sp,
        ),
        axis: local(ct * ci, si, st * ci),
    }
}
fn main() {
    let mut src = String::new();
    io::stdin().read_to_string(&mut src).unwrap();
    let mut stream = src.split_whitespace().map(|q| q.parse::<f64>().unwrap());
    let c = [
        stream.next().unwrap(),
        stream.next().unwrap(),
        stream.next().unwrap(),
    ];
    let n = stream.next().unwrap() as usize;
    let checks: Vec<_> = (0..n)
        .map(|_| (stream.next().unwrap() as usize, stream.next().unwrap()))
        .collect();
    let data = stream.collect::<Vec<_>>();
    assert_eq!(data.len() % 8, 0);
    let rows: Vec<_> = data.chunks_exact(8).map(|v| pose(c, v)).collect();
    let mut minimum = f64::INFINITY;
    let mut uncovered = vec![];
    for (j, p) in rows.iter().enumerate() {
        let mut best = f64::NEG_INFINITY;
        for &(i, mm) in &checks {
            let q = rows[i];
            let limit = if cfg!(wide_stock) { 0.427 } else { 0.411 };
            let bound = dist(p.center, q.center) + limit * dist(p.axis, q.axis);
            // Allow 10 micrometres for the pose record and float arithmetic.
            best = best.max(mm.min(30.) * 0.001 - bound - 0.00001);
        }
        if best <= 0. {
            uncovered.push(j)
        }
        minimum = minimum.min(best);
    }
    println!("{} {:.5} {:?}", rows.len(), minimum * 1000., uncovered);
}
