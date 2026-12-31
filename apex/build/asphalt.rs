// Road mesh generator. Stream one frustum-cullable sector at a time out of WASM.
// All material distances are physical metres, across the survey and along station.
const BLOCK: usize = 128;
const STRIDE: usize = 15;
type RoadVertex = [f32; STRIDE];
static mut VERTS: [RoadVertex; (BLOCK + 1) * 21] = [[0.; STRIDE]; (BLOCK + 1) * 21];
static mut FACES: [u16; BLOCK * 20 * 6] = [0; BLOCK * 20 * 6];
#[no_mangle]
pub unsafe extern "C" fn vertices() -> *const f32 {
    VERTS.as_ptr().cast::<f32>()
}
#[no_mangle]
pub unsafe extern "C" fn indices() -> *const u16 {
    FACES.as_ptr()
}
fn height(q: &Section, sign: i32, x: f32, u: f32) -> f32 {
    let curb = if sign == 0 {
        0.
    } else {
        let width = q[if sign < 0 { 9 } else { 10 }];
        0.006 + (width / 0.34).min(1.) * 0.044 * (u * std::f32::consts::PI).sin()
    };
    surface(q, x) + curb
}
#[no_mangle]
pub unsafe extern "C" fn build_sector(sector: usize, sign: i32) -> usize {
    if sector >= N / BLOCK {
        return 0;
    }
    let cells = if sign == 0 { 20 } else { 6 };
    let width_idx = if sign < 0 { 9 } else { 10 };
    let pitch = (cells + 1) as u16;
    let mut count = 0;
    for i in 0..=BLOCK {
        let ix = sector * BLOCK + i;
        let station = ix as f32 * LEN / N as f32;
        let a = &ROAD[(ix + N - 1) % N];
        let q = &ROAD[ix % N];
        let b = &ROAD[(ix + 1) % N];
        let dx = b[0] - a[0];
        let dz = b[1] - a[1];
        let ds = dx.hypot(dz);
        let (rx, rz) = (-dz / ds, dx / ds);
        let pressure = ((LIMIT[(ix + N - 15) % N] - LIMIT[(ix + 12) % N]) / 5.).clamp(0., 1.);
        for j in 0..=cells {
            let ixv = i * (cells + 1) + j;
            let frac = j as f32 / cells as f32;
            let t = if sign < 0 { 1. - frac } else { frac };
            let lateral = if sign == 0 {
                (2. * frac - 1.) * (q[5] + 0.221)
            } else {
                (q[5] + 0.085 + q[width_idx] * t) * sign as f32
            };
            let h = height(q, sign, lateral, t);
            let grade = (height(b, sign, lateral, t) - height(a, sign, lateral, t))
                / (ds * (1. - lateral * q[4])).max(0.38);
            let mut cross = bank_at(q, lateral);
            if sign != 0 {
                cross +=
                    sign as f32 * 0.044 * std::f32::consts::PI * (t * std::f32::consts::PI).cos()
                        / q[width_idx].max(0.34);
            }
            let len = (1. + grade * grade + cross * cross).sqrt();
            VERTS[ixv] = [
                q[0] + rx * lateral,
                h,
                q[1] + rz * lateral,
                (-rx * cross - rz * grade) / len,
                1. / len,
                (-rz * cross + rx * grade) / len,
                lateral,
                station,
                q[5],
                q[11],
                pressure,
                q[4],
                t,
                q[width_idx],
                LIMIT[ix % N],
            ];
            if i < BLOCK && j < cells && (sign == 0 || q[width_idx] > 0.005 || b[width_idx] > 0.005)
            {
                let u = ixv as u16;
                FACES[count..count + 6].copy_from_slice(&[
                    u,
                    u + 1,
                    u + pitch,
                    u + 1,
                    u + pitch + 1,
                    u + pitch,
                ]);
                count += 6;
            }
        }
    }
    count
}
