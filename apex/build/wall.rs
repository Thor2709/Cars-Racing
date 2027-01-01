// Sweep longitudinal barrier profiles, support sections and retaining mesh along a survey guide.
// Coordinates and texture scales are in metres, positive profile depth points away from the track.
const PANEL: usize = 45;
type Pole = [f32; 12];
type Vector = [f32; 3];
type FacePoint = [f32; 12];
type Cut = [f32; 2];
static mut GUIDES: [Pole; PANEL] = [[0.; 12]; PANEL];
static mut WALLS: [FacePoint; 8192] = [[0.; 12]; 8192];

#[no_mangle]
pub unsafe extern "C" fn guide_input() -> *mut f32 {
    GUIDES.as_mut_ptr().cast::<f32>()
}
#[no_mangle]
pub unsafe extern "C" fn barrier_vertices() -> *const f32 {
    WALLS.as_ptr().cast::<f32>()
}
fn offset(g: &Pole, p: Cut, along: f32) -> Vector {
    let w = if g[11].is_sign_negative() {
        -along
    } else {
        along
    };
    [
        g[0] + p[0] * g[3] + w * g[4],
        g[1] + p[1],
        g[2] + p[0] * g[4] - w * g[3],
    ]
}
fn delta3(a: Vector, b: Vector) -> Vector {
    [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
}
fn unit_cross(a: Vector, b: Vector) -> Vector {
    let (x, y, z) = (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    );
    let q = (x * x + y * y + z * z).sqrt().max(0.0000001);
    [x / q, y / q, z / q]
}
struct Strip {
    a: Pole,
    b: Pole,
    i: usize,
    flip: bool,
}
impl Strip {
    unsafe fn panel(&mut self, p: [Vector; 4], layer: f32, aux: f32, metric: [f32; 4]) {
        let order = if self.flip {
            [1, 0, 3, 2]
        } else {
            [0, 1, 2, 3]
        };
        let n = unit_cross(
            delta3(p[order[1]], p[order[0]]),
            delta3(p[order[3]], p[order[0]]),
        );
        for j in order {
            let side = usize::from(j == 1 || j == 2);
            let g = if side == 0 { &self.a } else { &self.b };
            let v = p[j];
            let u = metric[side];
            let t = metric[2 + usize::from(j >= 2)];
            WALLS[self.i] = [
                v[0],
                v[1],
                v[2],
                n[0],
                n[1],
                n[2],
                u,
                t,
                layer,
                aux,
                g[5],
                g[11].signum(),
            ];
            self.i += 1;
        }
    }
    unsafe fn sweep(&mut self, q: Cut, r: Cut, layer: f32, aux: f32) {
        self.panel(
            [
                offset(&self.a, q, 0.),
                offset(&self.b, q, 0.),
                offset(&self.b, r, 0.),
                offset(&self.a, r, 0.),
            ],
            layer,
            aux,
            [self.a[5], self.b[5], q[1], r[1]],
        );
    }
    unsafe fn slat(&mut self, q: Cut, r: Cut, layer: f32, aux: f32) {
        self.panel(
            [
                offset(&self.a, q, 0.),
                offset(&self.b, q, 0.),
                offset(&self.b, r, 0.),
                offset(&self.a, r, 0.),
            ],
            layer,
            aux,
            [self.a[5], self.b[5], q[0], r[0]],
        );
    }
    unsafe fn graphic(&mut self, back: f32, base: f32, height: f32) {
        let q = [back, base];
        let r = [back, base + height];
        let t = if self.flip { 1. } else { 0. };
        let dir = if self.flip { -1. } else { 1. };
        let u = t + dir * self.a[9];
        let w = dir * self.a[10];
        self.panel(
            [
                offset(&self.a, q, 0.),
                offset(&self.b, q, 0.),
                offset(&self.b, r, 0.),
                offset(&self.a, r, 0.),
            ],
            7.,
            self.a[8],
            [u, u + w, 0., 1.],
        );
    }
    unsafe fn mast(&mut self, base: Cut, tip: Cut, w: f32) {
        let ring = |c: Cut| {
            [
                offset(&self.a, [c[0] - w, c[1]], -w),
                offset(&self.a, [c[0] - w, c[1]], w),
                offset(&self.a, [c[0] + w, c[1]], w),
                offset(&self.a, [c[0] + w, c[1]], -w),
            ]
        };
        let a = ring(base);
        let b = ring(tip);
        for j in 0..4 {
            let k = (j + 1) % 4;
            self.panel(
                [a[j], a[k], b[k], b[j]],
                5.,
                j as f32,
                [0., 1., base[1], tip[1]],
            );
        }
    }
    unsafe fn solid(&mut self, detailed: bool) {
        let kind = self.a[6] as u32;
        let post = self.a[11] != 0.;
        let ad = self.a[8] > 0.;
        let net = self.a[7];
        match kind {
            0 => {
                // Three nested galvanized guard rails. The coarse profile keeps the same face and height.
                if detailed && !ad {
                    for j in 0..3 {
                        let h = j as f32 * 0.311 + 0.055;
                        let section = [
                            [0.054, h],
                            [0.003, h + 0.048],
                            [0.003, h + 0.088],
                            [0.062, h + 0.155],
                            [0.003, h + 0.221],
                            [0.003, h + 0.265],
                            [0.054, h + 0.313],
                        ];
                        for pair in section.windows(2) {
                            self.sweep(pair[0], pair[1], 0., 1.);
                        }
                    }
                } else {
                    self.sweep([0.02, -0.07], [0.02, 0.991], 0., 0.);
                }
                self.slat([0.054, 0.991], [0.125, 0.991], 5., 0.);
                if detailed {
                    // Use the actual double-sided W-section on the back too.
                    // A plain closure is needed only where the front is a flat ad panel.
                    if ad {
                        self.sweep([0.092, 0.974], [0.092, -0.025], 5., 2.);
                    } else {
                        self.slat([0.125,0.991],[0.145,0.956],5.,0.);
                        self.slat([0.054,0.055],[0.109,0.046],5.,0.);
                        if post {
                            // Stand-off plates tie each rail back to its upright.
                            for j in 0..3 {
                                let y=0.211+j as f32*0.311;
                                self.mast([0.127,y-0.061],[0.127,y+0.061],0.07);
                            }
                        }
                    }
                    if post && net < 1. {
                        self.mast([0.187, -0.24], [0.187, 1.045], 0.075);
                    }
                }
                if ad {
                    self.graphic(-0.052, 0.014, 1.081);
                }
            }
            1 | 3 | 5 => {
                let branded = self.a[8] == 16.;
                let h = if kind == 5 && branded {
                    0.93
                } else if kind == 5 {
                    0.635
                } else if kind == 1 {
                    1.072
                } else {
                    1.186
                };
                let t = if branded { 0.435 } else if kind == 5 { 0.258 } else { 0.398 };
                self.sweep([-0.038, -0.238], [0.017, h - 0.032], 1., h);
                self.slat([0.017, h - 0.032], [0.041, h], 1., h);
                self.slat([0.041, h], [t, h], 6., if branded { 2. } else { 1. });
                self.sweep([t, h], [t, -0.194], 1., if branded { 8. } else { h });
                if ad {
                    self.graphic(-0.045, 0.062, h - 0.106);
                }
            }
            2 => {
                // A continuous strapped belt below the exposed top course of tyres.
                self.sweep([-0.147, -0.485], [-0.147, 1.048], 2., 1.);
                self.sweep([-0.147, 1.048], [-0.12, 1.229], 2., 0.);
                self.slat([-0.12, 1.229], [1.254, 1.229], 3., 1.);
                self.sweep([1.254, 1.229], [1.254, -0.24], 2., 1.);
                if ad {
                    self.graphic(-0.169, 0.09, 1.105);
                }
            }
            _ => {
                self.sweep([-0.101, -0.352], [-0.101, 1.028], 4., 1.);
                self.slat([-0.101, 1.028], [-0.054, 1.095], 4., 1.);
                self.slat([-0.054, 1.095], [0.932, 1.095], 4., 0.);
                self.sweep([0.932, 1.095], [0.932, -0.229], 4., 1.);
                if ad {
                    self.graphic(-0.14, 0.06, 0.976);
                }
            }
        }
        if net > 1. {
            let x = if kind == 2 {
                1.364
            } else if kind == 4 {
                1.011
            } else {
                0.258
            };
            let w = if kind == 1 { 0.044 } else { 0.057 };
            if post {
                self.mast([x, -0.036], [x, net - 0.581], w);
            }
            if detailed {
                if post {
                    self.mast([x, net - 0.581], [x - 0.446, net + 0.012], w * 0.89);
                }
                self.sweep([x - 0.446, net - 0.021], [x - 0.446, net + 0.012], 5., 1.);
            }
        }
    }
    unsafe fn net(&mut self, detailed: bool) {
        let kind = self.a[6] as i32;
        let h = self.a[7];
        if h <= 1. {
            return;
        }
        let x = if kind == 2 {
            1.32
        } else if kind == 4 {
            0.977
        } else {
            0.227
        };
        let h0 = if kind == 2 { 1.08 } else { 0.943 };
        self.sweep([x, h0], [x, h - 0.58], 8., 1.);
        if detailed {
            self.sweep([x, h - 0.58], [x - 0.446, h], 8., 1.);
        }
    }
}
#[no_mangle]
pub unsafe extern "C" fn barrier(n: usize, pass: u32) -> usize {
    let mut dst = 0;
    if !(2..=PANEL).contains(&n) {
        return 0;
    }
    for i in 0..n - 1 {
        let a = GUIDES[i];
        if a[6] < 0. {
            continue;
        }
        let mut g = Strip {
            a,
            b: GUIDES[i + 1],
            i: dst,
            flip: !a[11].is_sign_negative(),
        };
        if pass == 2 {
            g.net(true)
        } else {
            g.solid(pass == 0)
        }
        dst = g.i;
    }
    dst
}
