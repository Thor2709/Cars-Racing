//! Visible material map for exterior-body inspection. Render the actual triangles
//! with opaque glazing. A visible cabin material can indicate an intersection.
//! No shading, lighting, AO, screen-space smoothing or alpha blending.
use std::slice;

#[derive(Clone, Copy)]
struct Pixel {
    x: f32,
    y: f32,
    r: f32,
}
impl Pixel {
    // Evaluate both orientations of a shared edge from the same sample.
    // Subtracting the other two weights magnifies error on thin triangles.
    fn edge(&self, b: Pixel, x: f32, y: f32) -> f64 {
        let (x, y) = (x as f64, y as f64);
        (self.x as f64 - x) * (b.y as f64 - y)
            - (self.y as f64 - y) * (b.x as f64 - x)
    }
}
fn project(v: &[[f32; 3]], cam: &[f32], w: usize) -> Vec<Pixel> {
    let (sa, ca) = cam[0].to_radians().sin_cos();
    let (sb, cb) = cam[1].to_radians().sin_cos();
    let (sr, cr) = cam[2].to_radians().sin_cos();
    let scale = w as f32 * 0.002;
    v.iter()
        .map(|&[x, y0, z]| {
            let y = y0 - 0.85;
            let ax = x * ca + z * sa;
            let az = z * ca - x * sa;
            let ay = az * sb - y * cb;
            let r = (cam[3] - az * cb - y * sb).recip();
            let f = cam[3] * cam[4] * r;
            Pixel {
                x: scale * (cam[5] + f * (ax * cr - ay * sr)),
                y: scale * (cam[6] + f * (ax * sr + ay * cr)),
                r,
            }
        })
        .collect()
}
/// The inputs are separate arrays of vertex positions, triangle indices with
/// a material ID, and seven camera coefficients. Provide w × h output bytes.
/// Each pointer and length must be valid for the duration of the call.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn inspect(
    v: *const [f32; 3],
    n: usize,
    f: *const [u32; 4],
    m: usize,
    camera: *const f32,
    w: usize,
    h: usize,
    output: *mut u8,
) -> i32 {
    unsafe { inspect_detail(v, n, f, m, camera, w, h, output, std::ptr::null_mut()) }
}

/// As inspect, with optional original face indices and camera-space
/// perspective-correct barycentric weights at each visible fragment.
/// The optional ninth pointer must accommodate w * h samples.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn inspect_detail(
    v: *const [f32; 3],
    n: usize,
    f: *const [u32; 4],
    m: usize,
    camera: *const f32,
    w: usize,
    h: usize,
    output: *mut u8,
    hit: *mut [f32; 3],
) -> i32 {
    if v.is_null()
        || f.is_null()
        || camera.is_null()
        || output.is_null()
        || w == 0
        || h == 0
        || w > 8192
        || h > 8192
    {
        return 0;
    }
    let (data, faces, camera, out) = unsafe {
        (
            slice::from_raw_parts(v, n),
            slice::from_raw_parts(f, m),
            slice::from_raw_parts(camera, 7),
            slice::from_raw_parts_mut(output, w * h),
        )
    };
    let points = project(data, camera, w);
    let mut depth = vec![0f32; w * h];
    out.fill(0);
    let mut detail = if hit.is_null() {
        None
    } else {
        if m >= 1 << 24 {
            return 0;
        }
        Some(unsafe { slice::from_raw_parts_mut(hit, w * h) })
    };
    for (face, &[i, j, k, mat]) in faces.iter().enumerate() {
        if i.max(j).max(k) as usize >= n {
            return 0;
        }
        let (a, b, c) = (points[i as usize], points[j as usize], points[k as usize]);
        let area = a.edge(b, c.x, c.y);
        if area == 0.0 {
            continue;
        }
        let inv = 1.0 / area;
        let x0 = a.x.min(b.x).min(c.x).floor() as usize;
        let x1 = w.min(a.x.max(b.x).max(c.x).ceil() as usize);
        let y0 = a.y.min(b.y).min(c.y).floor() as usize;
        let y1 = h.min(a.y.max(b.y).max(c.y).ceil() as usize);
        for row in y0..y1 {
            let y = row as f32 + 0.5;
            for col in x0..x1 {
                let x = col as f32 + 0.5;
                let wa = b.edge(c, x, y) * inv;
                let wb = c.edge(a, x, y) * inv;
                let wc = a.edge(b, x, y) * inv;
                if wa.min(wb).min(wc) < 0.0 {
                    continue;
                }
                let (wa, wb, wc) = (wa as f32, wb as f32, wc as f32);
                let z = a.r * wa + b.r * wb + c.r * wc;
                let index = row * w + col;
                if z > depth[index] {
                    depth[index] = z;
                    out[index] = mat as u8;
                    if let Some(target) = &mut detail {
                        target[index] = [face as f32, a.r * wa / z, b.r * wb / z];
                    }
                }
            }
        }
    }
    1
}
