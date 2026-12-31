//! Timing bench for four-stroke engines, outside the checkpoint 05 runtime.
//! No audio buffers or rendered signals are required. Engine and audio clients
//! can share the same fractional crank positions for arbitrary block sizes.
//! See docs/EstateEngineering.md and docs/PorscheStudy.md for sources, units and limits.
#[derive(Copy, Clone)]
pub struct Engine {
    pub order: &'static [u8],
    pub bore_mm: f64,
    pub stroke_mm: f64,
    pub compression: f64,
    // Cylinder numbers in each collector. Inlet / exhaust observer orientation
    // must come from an engine installation, not from this bit mask.
    pub grouping: Grouping,
}
/// Groups at the cylinder heads, upstream of any crossover, turbo or silencer.
/// A flat six has different bank numbering from a GM small block.
#[derive(Copy, Clone)]
pub enum Grouping {
    Inline,
    OddEven,
    Consecutive(u8),
}
impl Grouping {
    pub fn head(&self, cylinder: u8) -> u8 {
        match *self {
            Self::Inline => 0,
            Self::OddEven => 1 - (cylinder & 1),
            Self::Consecutive(last) => u8::from(cylinder > last),
        }
    }
}
pub const M4452: Engine = Engine {
    order: &[1, 3, 4, 2],
    bore_mm: 100.,
    stroke_mm: 78.9,
    compression: 8.,
    grouping: Grouping::Inline,
};
/// RoW 930/66 geometric base only, no assumption about WLS output.
pub const M93066: Engine = Engine {
    order: &[1, 6, 2, 4, 3, 5],
    bore_mm: 97.,
    stroke_mm: 74.4,
    compression: 7.,
    grouping: Grouping::Consecutive(3),
};
pub const B5254T4: Engine = Engine {
    order: &[1, 2, 4, 5, 3],
    bore_mm: 83.,
    stroke_mm: 93.2,
    compression: 8.5,
    grouping: Grouping::Inline,
};
pub const LS3: Engine = Engine {
    order: &[1, 8, 7, 2, 6, 5, 4, 3],
    bore_mm: 103.25,
    stroke_mm: 92.,
    compression: 10.7,
    grouping: Grouping::OddEven,
};
impl Engine {
    pub fn size_cc(&self) -> f64 {
        self.order.len() as f64 * self.bore_mm.powi(2) * std::f64::consts::PI * self.stroke_mm
            / 4000.
    }
    pub fn interval(&self) -> f64 {
        720. / self.order.len() as f64
    }
    pub fn events_per_second(&self, rpm: f64) -> f64 {
        rpm * self.order.len() as f64 / 120.
    }
    /// True slider-crank throw, measured away from TDC. Rod length is an
    /// input because the production centre distances need confirmation.
    pub fn piston_mm(&self, cycle_degrees: f64, cylinder: u8, rod_mm: f64) -> Option<f64> {
        let n = self.order.iter().position(|c| *c == cylinder)?;
        let radius = self.stroke_mm / 2.;
        if !rod_mm.is_finite() || rod_mm <= radius || !cycle_degrees.is_finite() {
            return None;
        }
        let t = (cycle_degrees - n as f64 * self.interval()).to_radians();
        let side = radius * t.sin();
        // Rationalised form avoids cancellation close to TDC.
        Some(
            radius * (1. - t.cos())
                + side * side / (rod_mm + (rod_mm * rod_mm - side * side).sqrt()),
        )
    }
    pub fn chamber_cc(&self, cycle_degrees: f64, cylinder: u8, rod_mm: f64) -> Option<f64> {
        let x = self.piston_mm(cycle_degrees, cylinder, rod_mm)?;
        Some(
            self.size_cc() / self.order.len() as f64
                * (1. / (self.compression - 1.) + x / self.stroke_mm),
        )
    }
}
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct TopDeadCentre {
    pub fraction: f64,
    pub cylinder: u8,
    pub collector: u8,
}
pub struct Crank {
    pub engine: Engine,
    // Ordered firing slots to the next compression TDC. Starting at slot
    // zero places cylinder 1 on compression TDC at the first running tick.
    next: usize,
    left: f64,
}
impl Crank {
    pub fn new(engine: Engine) -> Self {
        assert!(!engine.order.is_empty());
        Self {
            engine,
            next: 0,
            left: 0.,
        }
    }
    pub fn phase(&self) -> f64 {
        ((self.next as f64 - self.left) * self.engine.interval()).rem_euclid(720.)
    }
    /// Linearly interpolate RPM in time. Emit compression TDC events in
    /// [0,dt) in chronological order. Ignition, trapped charge and exhaust
    /// valve opening are separate physical events. This function is agnostic
    /// to fuelling so a coasting engine can move without producing flame.
    pub fn advance(
        &mut self,
        from: f64,
        to: f64,
        dt: f64,
        mut emit: impl FnMut(TopDeadCentre),
    ) -> bool {
        if !(0.0..=1.0).contains(&dt)
            || !(0.0..=48000.).contains(&from)
            || !(0.0..=48000.).contains(&to)
        {
            return false;
        }
        let start = self.engine.events_per_second(from) * dt;
        let end = self.engine.events_per_second(to) * dt;
        let total = (start + end) * 0.5;
        if total == 0. {
            return true;
        }
        let eps = 1.0e-12_f64 * total.max(1.);
        while self.left < total - eps {
            let passed = self.left;
            let t = if passed == 0. {
                0.
            } else {
                2. * passed / (start + (start * start + 2. * (end - start) * passed).max(0.).sqrt())
            };
            let cylinder = self.engine.order[self.next];
            emit(TopDeadCentre {
                fraction: t.clamp(0., 1. - f64::EPSILON),
                cylinder,
                collector: self.engine.grouping.head(cylinder),
            });
            self.next = (self.next + 1) % self.engine.order.len();
            self.left += 1.;
        }
        self.left = (self.left - total).max(0.);
        if self.left < eps {
            self.left = 0.;
        }
        true
    }
}

#[cfg(test)]
mod test {
    use super::*;
    fn collect(engine: Engine, from: f64, to: f64, steps: usize) -> Vec<(u8, f64)> {
        let mut c = Crank::new(engine);
        let mut out = vec![];
        for step in 0..steps {
            let f = |i| from + (to - from) * i as f64 / steps as f64;
            assert!(c.advance(f(step), f(step + 1), 1. / steps as f64, |evt| {
                assert!((0.0..1.0).contains(&evt.fraction));
                out.push((evt.cylinder, (step as f64 + evt.fraction) / steps as f64));
            }));
        }
        out
    }
    #[test]
    fn bore_stroke_and_cadence() {
        for (engine, displacement, step, hz) in [
            (LS3, 6162., 90., 400),
            (B5254T4, 2521., 144., 250),
            (M4452, 2479., 180., 200),
            (M93066, 3299., 120., 300),
        ] {
            assert_eq!(engine.size_cc().round(), displacement);
            assert_eq!(engine.interval(), step);
            let out = collect(engine, 6000., 6000., 120);
            assert_eq!(out.len(), hz);
            for (i, (n, t)) in out.iter().enumerate() {
                assert_eq!(*n, engine.order[i % engine.order.len()]);
                assert!((t - i as f64 / hz as f64).abs() < 1e-9);
            }
        }
    }
    #[test]
    fn slider_crank_extrema_and_clearance() {
        for engine in [LS3, B5254T4, M4452, M93066] {
            for (i, c) in engine.order.iter().enumerate() {
                // Test geometry only. No assumption about actual rod length.
                for rod in [128., 152., 176.] {
                    let zero = i as f64 * engine.interval();
                    let chamber = |a| engine.chamber_cc(a, *c, rod).unwrap();
                    assert!(engine.piston_mm(zero, *c, rod).unwrap().abs() < 1e-9);
                    assert!(
                        (chamber(zero + 180.) / chamber(zero) - engine.compression).abs() < 1e-9
                    );
                    assert!(engine.piston_mm(zero + 90., *c, rod).unwrap() > engine.stroke_mm / 2.);
                    for i in 0..720 {
                        let x = engine.piston_mm(i as f64, *c, rod).unwrap();
                        assert!(x >= 0. && x <= engine.stroke_mm + 1e-8);
                    }
                }
            }
        }
        assert_eq!(LS3.piston_mm(0., 2, 20.), None);
        assert_eq!(B5254T4.piston_mm(6., 6, 144.), None);
    }
    #[test]
    fn sample_and_physics_tick_boundaries() {
        for engine in [LS3, B5254T4, M4452, M93066] {
            for (from, to) in [(0., 6000.), (6200., 0.), (850., 5523.5), (6000., 6000.)] {
                let reference = collect(engine, from, to, 1);
                for rate in [120, 375, 44100, 48000, 96000] {
                    let actual = collect(engine, from, to, rate);
                    assert_eq!(
                        reference.len(),
                        actual.len(),
                        "{} {} {} {}",
                        engine.order.len(),
                        from,
                        to,
                        rate
                    );
                    for (a, b) in reference.iter().zip(actual.iter()) {
                        assert!(a.0 == b.0 && (a.1 - b.1).abs() < 1e-9);
                    }
                }
            }
        }
    }
    #[test]
    fn collector_sequence() {
        let mut crank = Crank::new(LS3);
        let mut banks = vec![];
        crank.advance(1200., 1200., 0.1, |x| banks.push(x.collector));
        assert_eq!(banks, [0, 1, 0, 1, 1, 0, 1, 0]);
        assert!(crank.phase().abs() < 1e-9);
    }
    #[test]
    fn air_cooled_and_water_cooled_head_order() {
        for (engine, expected, banks) in [
            (M93066, &[1, 6, 2, 4, 3, 5][..], &[0, 1, 0, 1, 0, 1][..]),
            (M4452, &[1, 3, 4, 2][..], &[0, 0, 0, 0][..]),
        ] {
            let mut crank = Crank::new(engine);
            let mut events = Vec::new();
            let mut collectors = Vec::new();
            crank.advance(1200., 1200., 0.1, |ev| {
                events.push(ev.cylinder);
                collectors.push(ev.collector);
            });
            assert_eq!(events, expected);
            assert_eq!(collectors, banks);
            assert!(crank.phase().abs() < 1e-9);
        }
    }
    #[test]
    fn opposed_pairs_and_inline_crank_pins() {
        // Paired cylinders reach the same throw, one full revolution apart
        // in the four-stroke cycle. This checks ordering as well as cadence.
        for (engine, pairs) in [
            (M4452, &[(1, 4), (2, 3)][..]),
            (M93066, &[(1, 4), (2, 5), (3, 6)][..]),
        ] {
            for step in 0..720 {
                for &(l, r) in pairs {
                    let x = |c| engine.piston_mm(step as f64, c, 144.).unwrap();
                    assert!((x(l) - x(r)).abs() < 1e-9);
                }
            }
        }
    }
    #[test]
    fn stopped_and_bad_ticks_preserve_state() {
        let mut c = Crank::new(B5254T4);
        c.advance(1000., 1500., 0.005, |_| {});
        let t = c.phase();
        assert!(c.advance(0., 0., 1., |_| panic!()));
        assert!(!c.advance(-1., 1000., 0.01, |_| panic!()));
        assert!(!c.advance(1., f64::NAN, 1., |_| panic!()));
        assert_eq!(c.phase(), t);
    }
}
