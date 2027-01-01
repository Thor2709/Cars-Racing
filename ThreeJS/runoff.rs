// Barycentric heights sampled from the actual ground mesh. Ordered by physical distance from each edge.
include!("env/runoff.rs");
const SIDE_BYTES: usize = 2 + 3 * BREAKS.len();
const ZONES: &[u8; N * 2 * SIDE_BYTES] = include_bytes!("env/runoff.bin");
fn zone(i: usize, x: f32) -> usize {
    (2 * (i & (N - 1)) + usize::from(x > 0.)) * SIDE_BYTES
}
fn mm(j: usize) -> f32 {
    f32::from(u16::from_le_bytes([ZONES[j], ZONES[j + 1]])) * 0.001
}
unsafe fn sector_pair(s: f32) -> (usize, f32) {
    let f = s * N as f32 / LEN;
    (f.floor() as i32 as usize & (N - 1), f - f.floor())
}
fn sample_pair(d: f32) -> (usize, f32) {
    let hi = BREAKS
        .partition_point(|v| *v < d)
        .clamp(1, BREAKS.len() - 1);
    let lo = hi - 1;
    (
        lo,
        ((d - BREAKS[lo]) / (BREAKS[hi] - BREAKS[lo])).clamp(0., 1.),
    )
}
#[no_mangle]
pub unsafe extern "C" fn rail(s: f32, x: f32) -> f32 {
    let (i, f) = sector_pair(s);
    let l = mm(zone(i, x));
    l + (mm(zone(i + 1, x)) - l) * f
}
#[no_mangle]
pub unsafe extern "C" fn pavement(s: f32, x: f32) -> u8 {
    let (i, t) = sector_pair(s);
    let j = (i + usize::from(t >= 0.5)) & (N - 1);
    let edge = x.abs() - ROAD[j][5];
    if edge <= 0.228 {
        return 0;
    }
    let (k, f) = sample_pair(edge);
    ZONES[zone(j, x) + 4 + 3 * (k + usize::from(f > 0.5))]
}
// A terrain triangle can cut underneath the kerb. Match the substrate
// used by level(), the body reference plane and all four tyre samples.
unsafe fn ground_at(s: f32, q: &Section, x: f32) -> f32 {
    if PAD.is_some(){return surface(q,x);}
    let base=terrain_at(s,q,x);
    if !gerlach_kerb(s,x){return base}
    kerb_bed(s,x,q,shoulder(s,q,x).2,base)
}
unsafe fn terrain_at(s: f32, q: &Section, x: f32) -> f32 {
    let margin = x.abs() - q[5];
    let scanned=sampled_edge(s,x);
    if margin <= 0.117 || (margin<=0.221 && scanned==0.) {
        return surveyed_surface(s, q, x);
    }
    let (i, t) = sector_pair(s);
    let (k, f) = sample_pair(margin);
    let z = |j: usize| {
        let a = zone(j, x) + 2 + 3 * k;
        let y = mm(a);
        y + (mm(a + 3) - y) * f
    };
    let a = z(i);
    let y = a + (z(i + 1) - a) * t;
    let w = ((margin - 0.221) * 2.1).min(1.)
        .max(scanned*edge_fade((margin-0.117)/0.237));
    surface(q, x) * (1. - w) + w * y
}
#[no_mangle]
pub unsafe extern "C" fn level(s: f32, x: f32) -> f32 {
    ground_at(s, &road_at(s), x)
}
unsafe fn local_bank(s: f32, q: &Section, x: f32) -> f32 {
    if PAD.is_some(){return bank_at(q,x);}
    if x.abs() <= q[5] {
        surveyed_bank(s, q, x)
    } else {
        clamp(
            (ground_at(s, q, x + 0.79) - ground_at(s, q, x - 0.79)) / 1.58,
            0.53,
        )
    }
}
unsafe fn collision(c: &mut State, rig: &[f32; 9],manual:bool) {
    if PAD.is_some(){return;}
    if c.lane.abs() < 3.18 {
        return;
    }
    let (a, b) = c.heading.sin_cos();
    let half = 0.5 * (a.abs() * rig[7] + b.abs() * rig[8]);
    let side = c.lane.signum();
    let x = c.lane.abs();
    let width = rail(c.s, c.lane) - half;
    if x <= width {
        return;
    }
    let impact = (c.side * b + c.v * a) * side;
    c.lane = (width - 0.024) * side;
    if impact > 0. {
        if manual{
            // Slide against the rail in the local tangent frame. Do not
            // snap the driver's car into the direction of the racing line.
            let tangent=c.v*b-c.side*a;
            let t=tangent-clamp(tangent,impact*0.27);
            let n= -impact*side*0.13;
            c.v=t*b+n*a;
            c.side= -t*a+n*b;
            let arm=(0.5*rig[7]*a.signum()*b-0.5*rig[8]*a*b.signum()).clamp(-1.8,1.8);
            c.yaw=clamp(0.6*c.yaw-arm*impact*0.09,1.65);
            return;
        }
        let scrape = (0.019 * c.v + 0.53 * impact).min(c.v * 0.42);
        c.v = (c.v - scrape).max(0.);
        c.heading = -side * (0.031 + impact * 0.0045).min(0.164);
        c.yaw *= -0.11;
        c.side = -side * (impact * 0.117).min(1.3);
    }
}
