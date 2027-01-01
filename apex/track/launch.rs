//! Bake start-grid launch pairs, rubber on the approach and tyre tracks
//! around Tarzan. Coordinates are station (m) and lateral offset (m).
//! This is visual wear from a *previous* event. It never alters the grip solver.
use std::io::{self, Write};

const P: usize = 38; // samples per metre along the tangent
const A: usize = 14; // samples per metre laterally
const LEN: usize = 640 * P;
const W: usize = 80 * P + 32;
const H: usize = 8 * 256;
const FIRST: f32 = -248.;
fn ease(t: f32, a: f32, b: f32) -> f32 {
    let u = ((t - a) / (b - a)).clamp(0., 1.);
    u * u * (3. - 2. * u)
}
fn span(s: f32, start: f32, finish: f32, taper: f32) -> f32 {
    ease(s, start, start + taper) * ease(s, finish, finish - taper)
}
fn stamp(row: &mut [f32], x: f32, half: f32, opacity: f32, groove: f32) {
    if opacity <= 0. {
        return;
    }
    let cx = x * A as f32 + 127.5;
    let size = half * A as f32;
    let start = (cx - size - 1.).floor().max(0.) as usize;
    let end = ((cx + size + 1.5) as usize).min(row.len());
    if end <= start {
        return;
    }
    for (i, y) in row[start..end].iter_mut().enumerate() {
        let u = (i + start) as f32 - cx;
        let falloff = (size + 0.5 - u.abs()).clamp(0., 1.);
        let bite = 1. - groove * ease(u.abs(), 0.78, 0.03);
        *y += falloff * opacity * bite;
    }
}
fn sweep(row: &mut [f32], s: f32) {
    // Grid launch marks in both columns. Alternate box offset and heading.
    for j in 0..30 {
        let d = if j % 2 == 0 { -1. } else { 1. };
        let phase = 1.71 * j as f32;
        let pole = -2.53 - 8. * j as f32;
        let t = s - pole;
        if !(-7.0..40.).contains(&t) {
            continue;
        }
        let x = d * 2.915 - 0.325 + d * (0.08 * phase.sin() - 0.28 * ease(t, 1., 23.));
        let ink = span(t, -4.57, 10. + 5. * phase.cos(), 1.6);
        let flick = (s * 3.41 + phase).sin() * 0.017;
        for side in [-1., 1.] {
            let centre = x + side * 0.817 + flick;
            stamp(
                row,
                centre,
                0.168,
                ink * (0.137 + 0.077 * phase.sin()) * (1. + 0.23 * (s * 9.5).cos()),
                0.21,
            );
            stamp(
                row,
                centre - 0.04,
                0.259,
                0.047 * span(t, -6., 31.2, 3.),
                0.14,
            );
        }
    }
    let through = span(s, -247., 391., 14.);
    let zone = span(s, 78., 379., 62.);
    let bend = ease(s, 252., 314.);
    let exit = ease(s, 325., 390.);
    let line = -0.31 - 4.32 * ease(s, -54., 229.) + 8.63 * bend - 7.46 * exit;
    // Different drivers feed into the braking lanes from both sides.
    for i in 0..26 {
        let a = i as f32;
        let p = 4.786 * a;
        let drift = (s * 0.025 + p).cos() * 0.241 + (s * 0.066 + 2.37 * p).sin() * 0.081;
        let left = line + (0.84 * p).sin() * 0.76 + drift;
        let outside = (1.55 * p).cos() * 4.63 + 0.59 * (p + s * 0.0085).cos();
        let x = outside + (left - outside) * ease(s, -88. + p * 0.51, 210. + 31. * p.sin());
        let t = 0.79 + 0.21 * ((s + 2. * p) * (0.076 + 0.016 * (a * 0.23).sin())).cos();
        for side in [-1., 1.] {
            let tyre = x + side * (0.77 + 0.13 * p.cos());
            stamp(row, tyre, 0.124, t * through * (0.02 + zone * 0.012), 0.17);
            stamp(row, tyre, 0.247, t * through * 0.011, 0.);
        }
    }
    // Short steering corrections visible on the straight in the race photo.
    for (at, x, delta, len, fade) in [
        (16., -0.98, 1.11, 17., 0.28),
        (34., 0.21, -1.73, 24., 0.31),
        (51., -0.8, 1.79, 22., 0.32),
        (70., 0.15, -2.89, 32., 0.27),
        (93., -1.43, 1.78, 38., 0.29),
        (116., -0.14, -2.26, 27., 0.22),
        (130., -3.14, 1.13, 49., 0.27),
        (170., -2.77, -1.24, 35., 0.19),
    ] {
        let a = (s - at) / len;
        let t = span(a, 0., 1., 0.123);
        if t == 0. {
            continue;
        }
        for sign in [-1., 1.] {
            let y = x
                + delta * ease(a, 0.02, 0.97)
                + sign * (0.85 - 0.18 * (std::f32::consts::PI * a).sin());
            stamp(
                row,
                y,
                0.151,
                fade * t * (0.94 + 0.06 * (s * 11.).cos()),
                0.29,
            );
            stamp(
                row,
                y - 0.238 * delta * (3.14 * a).sin(),
                0.128,
                fade * t * 0.372,
                0.176,
            );
        }
    }
    // First-corner traffic fans out beyond the optimum single-car path.
    for i in 0..18 {
        let j = i as f32;
        let a = 3.959 * j;
        let k = (j / 17.).powf(1.38);
        let lane = -4.926 + 8.93 * k + 0.263 * a.sin();
        let arc = ease(s, 242. + 19. * a.sin(), 303. + 16. * a.cos());
        let to = 3.91 - 5.36 * k + 0.42 * (a * 2.31).cos();
        let x = lane + (to - lane) * arc + (-3.73 - to) * exit + 0.173 * (s * 0.107 + a).sin();
        let envelope = span(s, 131. + 47. * a.cos(), 345. + 27. * a.sin(), 31.);
        let pressure = 0.73 + 0.206 * (s * 0.162 + a).cos() + 0.057 * (s * 5. + a).sin();
        let opaque = if i % 4 == 0 { 0.38 } else { 0.129 };
        for sign in [-1., 1.] {
            let tyre = x + sign * (0.84 + 0.05 * a.cos());
            stamp(row, tyre, 0.137, opaque * envelope * pressure, 0.19);
            stamp(row, tyre + 0.143, 0.161, 0.032 * envelope, 0.19);
        }
    }
}
fn main() -> io::Result<()> {
    let mut out = vec![0u8; W * H];
    for line in 0..8 {
        for column in 0..W {
            // Sixteen-texel gutters make derivatives at row boundaries safe.
            let k = (line * (W - 32) + column).saturating_sub(16).min(LEN - 1);
            let s = FIRST + (k as f32 + 0.5) / P as f32;
            let mut row = [0.; 256];
            if k > 0 && k < LEN - 1 {
                sweep(&mut row, s);
            }
            for (j, density) in row.iter().enumerate() {
                let d = density.clamp(0., 2.85);
                out[(256 * line + j) * W + column] = ((1. - (-d).exp()) * 63.).round() as u8 * 4;
            }
        }
    }
    io::stdout().lock().write_all(&out)
}
#[test]
fn test_fade_and_stamp() {
    assert_eq!(span(3., 1., 6., 1.), 1.);
    assert_eq!(span(0., 1., 6., 1.), 0.);
    let mut sample = [0.; 256];
    stamp(&mut sample, 0., 0.13, 0.37, 0.19);
    assert!(sample.iter().eq(sample.iter().rev()));
    assert!(sample.iter().filter(|x| **x > 0.).count() >= 4);
    assert!(sample.iter().sum::<f32>() < 1.36);
}
#[test]
fn test_domains() {
    for t in -248..=392 {
        let mut sample = [0.; 256];
        sweep(&mut sample, t as f32);
        assert!(sample.iter().all(|y| y.is_finite() && *y >= 0.));
        if t == -248 || t == 392 {
            assert!(sample.iter().all(|y| *y == 0.));
        }
    }
}
