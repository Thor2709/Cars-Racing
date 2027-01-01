// Road mesh generator. Stream one frustum-cullable sector at a time out of WASM.
// All material distances are physical metres, across the survey and along station.
const BLOCK: usize = 128;
const STRIDE: usize = 15;
const MAX_SPANS: usize = 60;
type RoadVertex = [f32; STRIDE];
static mut VERTS: [RoadVertex; (BLOCK + 1) * (MAX_SPANS+1)] = [[0.; STRIDE]; (BLOCK + 1) * (MAX_SPANS+1)];
static mut FACES: [u16; BLOCK * MAX_SPANS * 6] = [0; BLOCK * MAX_SPANS * 6];
#[no_mangle]
pub unsafe extern "C" fn vertices() -> *const f32 {
    VERTS.as_ptr().cast::<f32>()
}
#[no_mangle]
pub unsafe extern "C" fn indices() -> *const u16 {
    FACES.as_ptr()
}
// One signed fixed point paint coordinate per side per profile.
// Keep the phase unwrapped across panels to interpolate smoothly across
// vertices. Missing intervals retain the original course-wide estimate.
const KERB_PHASE:&[u8;N*4]=include_bytes!("env/kerb06.bin");
#[inline]
fn paint_phase(i:usize,sign:i32,s:f32)->f32 {
    let at=(i%N)*4+2*usize::from(sign>0);
    let bits=i16::from_le_bytes([KERB_PHASE[at],KERB_PHASE[at+1]]);
    if bits==i16::MIN {(s+1.685)/4.72} else {bits as f32/256.}
}
fn height(s:f32, q: &Section, sign: i32, x: f32, u: f32) -> f32 {
    let curb = if sign == 0 {
        0.
    } else {
        let width = q[if sign < 0 { 9 } else { 10 }];
        0.006 + (width / 0.34).min(1.) * kerb_crest(s,x) * (u * std::f32::consts::PI).sin()
    };
    if sign != 0 && (gerlach_kerb(s,x) || sampled_edge(s,x)>0.) {
        // Sample the complete toe and substrate, like each tyre in the dynamics model.
        return unsafe { ground_at(s,q,x) } + curb;
    }
    surveyed_surface(s, q, x) + curb
}
// Only sectors 5 and 6 need a threefold finer cross-section. The transition
// row at each end uses the neighbour's 20 edges to avoid T-junctions.
#[no_mangle]
pub extern "C" fn sector_pitch(sector: usize, sign: i32) -> usize {
    if sector >= N / BLOCK {0}
    else if sign != 0 {7}
    else if sector == 5 || sector == 6 {MAX_SPANS + 1}
    else {21}
}
#[no_mangle]
pub unsafe extern "C" fn build_sector(sector: usize, sign: i32) -> usize {
    if sector >= N / BLOCK {
        return 0;
    }
    let cells = sector_pitch(sector,sign)-1;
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
            let h = height(station,q, sign, lateral, t);
            let mut grade = (height(station+ds,b, sign, lateral, t) - height(station-ds,a, sign, lateral, t))
                / (ds * (1. - lateral * q[4])).max(0.38);
            let mut cross = surveyed_bank(station, q, lateral);
            if sign != 0 {
                cross +=
                    sign as f32 * kerb_crest(station,lateral) * std::f32::consts::PI * (t * std::f32::consts::PI).cos()
                        / q[width_idx].max(0.34);
            }
            if sign != 0 && (gerlach_kerb(station, lateral)||sampled_edge(station,lateral)>0.) {
                // Differentiate the complete transition, including the slope at both toes.
                cross=(deck(station,lateral+0.014)-deck(station,lateral-0.014))/0.028;
                grade=(deck(station+0.15,lateral)-deck(station-0.15,lateral))
                    /(0.30*(1.-lateral*q[4])).max(0.12);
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
                if sign==0 {LIMIT[ix % N]}else{paint_phase(ix,sign,station)},
            ];
            if i < BLOCK && j < cells && (sign == 0 || q[width_idx] > 0.005 || b[width_idx] > 0.005)
            {
                let u = ixv as u16;
                let incoming=sector==5 && i==0;
                let outgoing=sector==6 && i+1==BLOCK;
                if sign==0 && (incoming||outgoing){
                    if j%3!=0 {continue}
                    let v=u+pitch;
                    let f=if incoming {
                        [u,u+3,v+1, u+3,v+2,v+1, u+3,v+3,v+2, u,v+1,v]
                    } else {
                        [u,u+1,v, u+1,u+2,v, u+2,v+3,v, u+2,u+3,v+3]
                    };
                    FACES[count..count+12].copy_from_slice(&f);
                    count+=12;
                    continue;
                }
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
