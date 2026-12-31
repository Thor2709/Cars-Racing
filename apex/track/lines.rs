//! Trace continuous paired edge markings through temporary overpainting, shadow,
//! pit merge and bridges. Scoring and pair width change are independent costs.
use std::{
    fs::File,
    io::{Read, Write},
};
const N: usize = 8192;
const D: usize = 240;
const W: usize = 126;
const S: usize = D * W;
const LOOP: usize = 204;
fn main() {
    let suffix = std::env::args().nth(1).unwrap_or_default();
    let mut score = vec![[0f32; 924]; N];
    File::open(format!("cache/edges{}.f32", suffix))
        .unwrap()
        .read_exact(unsafe {
            std::slice::from_raw_parts_mut(score.as_mut_ptr().cast::<u8>(), N * 924 * 4)
        })
        .unwrap();
    let mut last = vec![0f32; S];
    let mut next = last.clone();
    let mut path = vec![0i8; (N + LOOP) * S];
    for h in 0..N + LOOP {
        let sc = &score[(h + N - LOOP) % N];
        // 8 cm columns. Right line is left + (95 + j) pixels.
        for i in 0..D {
            let l = sc[i];
            let center = (i as f32 - 128.) * 0.08;
            for j in 0..W {
                let mut best = -1.0e9;
                let mut which = 0i8;
                let idx = i * W + j;
                for x in -2i32..=2 {
                    let a = (i as i32 + x) as usize;
                    if a >= D {
                        continue;
                    }
                    let k = a * W + j;
                    let mut val = last[k];
                    let mut d = 0;
                    if j > 0 && last[k - 1] - 0.131 > val {
                        val = last[k - 1] - 0.131;
                        d = -1
                    }
                    if j < W - 1 && last[k + 1] - 0.131 > val {
                        val = last[k + 1] - 0.131;
                        d = 1
                    }
                    val -= 0.065 * (x as f32 + d as f32 * 0.5).abs() + 0.044 * (x * x) as f32;
                    if val > best {
                        best = val;
                        which = (3 * x + d) as i8;
                    }
                }
                let w = (j as f32 - 45.) * 0.08;
                let center = center + 0.5 * w;
                let cost = center * center * 0.0026 + w * w * 0.0054;
                next[idx] = best + l + sc[462 + i + 95 + j] - cost;
                path[h * S + idx] = which;
            }
        }
        if h % 50 == 0 {
            let max = next.iter().copied().fold(-1.0e9f32, f32::max);
            next.iter_mut().for_each(|v| *v -= max);
        }
        std::mem::swap(&mut next, &mut last);
    }
    let mut i = last
        .iter()
        .enumerate()
        .max_by(|a, b| a.1.total_cmp(b.1))
        .unwrap()
        .0;
    let mut out = vec![[0i32; 2]; N];
    for h in (LOOP..N + LOOP).rev() {
        let col = (i / W) as i32 + 122;
        out[h - LOOP] = [col, col + 95 + (i % W) as i32];
        let val = path[h * S + i] as i32;
        let x = (val + 1).div_euclid(3);
        i = (i as i32 + x * W as i32 + (val - 3 * x)) as usize;
    }
    File::create(format!("cache/pair{}.bin", suffix))
        .unwrap()
        .write_all(unsafe { std::slice::from_raw_parts(out.as_ptr().cast::<u8>(), 8 * N) })
        .unwrap();
}
