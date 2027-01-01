// A charge-conserving, single-zone cylinder for live audio.
// SI units: kg, K, m^3, Pa, J, kg/s. The working fluid is an ideal
// gas with temperature-dependent heat capacity. Fresh mass represents
// the unburnt charge. Reaction changes species and energy but not total
// mass. The imposed crank speed comes from the vehicle, not this model.
use std::f32::consts::{TAU,PI};
const R:f32=287.05;
const GAMMA:f32=1.342;
const ATM:f32=101325.;
const N:usize=1440; // half crank degrees in a four-stroke cycle
const Q:usize=2048;
const SINDEX:usize=8;
include!("motor_spec.rs");

// cv(T) = A+B*T, J/(kg K). A one-species surrogate for the charge,
// including the increase of heat capacity at combustion temperature.
// GAMMA is used in the compact nozzle table only.
const A:f32=675.;
const B:f32=0.203;
fn specific(t:f32)->f32{t*(A+0.5*B*t)}
fn add_exact(value:&mut f32,carry:&mut f32,inc:f32){
    let d=inc-*carry;
    let n=*value+d;
    *carry=(n-*value)-d;
    *value=n;
}
#[derive(Clone,Copy,Default)]
struct Gas { m:f32, fresh:f32, e:f32, carry:[f32;3] }
#[derive(Clone,Copy,Default)]
struct Stream {p:f32,t:f32, inv_speed:f32, fraction:f32}
impl Gas{
    fn at(p:f32,t:f32,v:f32,fraction:f32)->Self{
        let m=p*v/(R*t);
        Self{m,fresh:m*fraction,e:m*specific(t),carry:[0.;3]}
    }
    #[inline]fn p(self,v:f32)->f32{self.m*R*self.t()/v}
    #[inline]fn t(self)->f32{
        let e=self.e/self.m;
        2.*e/(A+(A*A+2.*B*e).sqrt())
    }
    #[inline]fn stream(self,v:f32)->Stream{
        let t=self.t();
        Stream{p:self.m*R*t/v,t,inv_speed:1./(R*t).sqrt(),fraction:(self.fresh/self.m).clamp(0.,1.)}
    }
    #[inline]fn heat(&mut self,q:f32){add_exact(&mut self.e,&mut self.carry[2],q)}
    fn add(&mut self,flux:Charge){
        add_exact(&mut self.m,&mut self.carry[0],flux.dm);
        add_exact(&mut self.fresh,&mut self.carry[1],flux.fresh);
        self.heat(flux.h);
    }
    fn remove(&mut self,flux:Charge){
        self.add(Charge{dm:-flux.dm,fresh:-flux.fresh,h:-flux.h})
    }
    #[inline]fn move_wall(&mut self,v0:f32,v1:f32)->f32{
        // Closed reversible move. Solve A ln(T1/T0)+B(T1-T0)=R ln(V0/V1).
        // Symmetric log and a corrected local exponential avoid pow per valve.
        let t=self.t();
        let x=(v0-v1)/(v0+v1);
        let y=2.*R*x*(1.+x*x*(1./3.+x*x*0.2));
        let cv=A+B*t;
        let z=y/cv;
        let z=z-(B*t*z*z*(0.5+z*(1./6.+z/24.)))/(cv+B*t*z*(1.+0.5*z));
        let dtemp=t*z*(1.+z*(0.5+z*(1./6.+z*(1./24.+z/120.))));
        let d=self.m*dtemp*(cv+0.5*B*dtemp);
        self.heat(d);
        -d
    }
}
#[derive(Clone,Copy,Default)]
struct Charge {dm:f32,fresh:f32,h:f32}
impl Charge {
    fn from(up:Stream,dm:f32)->Self{
        Self{dm,fresh:dm*up.fraction,h:dm*(specific(up.t)+R*up.t)}
    }
}
#[derive(Clone,Copy,Default)]
struct Ports{v:f32,intake:f32,exhaust:f32}
struct Table {
    wheel:[Ports;N+1],
    // Interpolate on sqrt(1-pressure ratio) to resolve the limit near
    // equal pressures. The table includes the critical (choked) branch.
    mach:[f32;Q+1],burn:[f32;Q+1],pilot:[f32;Q+1],
}
fn nozzle(ratio:f32)->f32{
    let pr=ratio.clamp((2./(GAMMA+1.)).powf(GAMMA/(GAMMA-1.)),1.);
    let g=pr.powf(1./GAMMA);
    ((2.*GAMMA/(GAMMA-1.))*g*g*(1.-pr.powf((GAMMA-1.)/GAMMA))).max(0.).sqrt()
}
fn lift(deg:f32,start:f32,end:f32)->f32{
    if deg<=start||deg>=end{return 0.}
    let x=(PI*(deg-start)/(end-start)).sin();
    x*x
}
fn burned(z:f32,k:f32)->f32{
    // Cumulative Wiebe heat-release curve, normalised at end of burn.
    let a=6.907755;
    (1.-(-a*z.clamp(0.,1.).powf(k)).exp())/0.999
}
#[inline]fn interp(p:&[f32;Q+1],z:f32)->f32{
    let x=z*Q as f32;
    let a=(x as usize).min(Q-1);
    p[a]+(p[a+1]-p[a])*(x-a as f32)
}
impl Table{
    fn init(&mut self,s:Spec){
        for j in 0..=Q{
            let z=j as f32/(Q as f32);
            let r=1.-(z as f64)*(z as f64);
            let g=GAMMA as f64;
            let pr=r.max((2./(g+1.)).powf(g/(g-1.)));
            self.mach[j]=((2.*g/(g-1.))*pr.powf(2./g)*(1.-pr.powf((g-1.)/g))).sqrt()as f32;
            self.burn[j]=burned(z,if s.diesel{2.1}else{3.12});
            self.pilot[j]=burned(z,2.64);
        }
        let [io,ic,eo,ec]=s.cams;
        // Discharge coefficient times geometric valve curtain/throat area.
        let ia=s.bore*s.bore*1e-6*if s.two_valve{0.102}else{0.143};
        for j in 0..=N{
            let deg=j as f32*0.5;
            let (a,b)=(deg*PI/180.).sin_cos();
            let f=0.5*(1.-b+s.rod-(s.rod*s.rod-a*a).sqrt());
            self.wheel[j]=Ports{
                v:(1./(s.cr-1.)+f)*s.volume(),
                intake:ia*lift(deg,360.-io,540.+ic),
                exhaust:0.84*ia*lift(deg,180.-eo,360.+ec),
            };
        }
        self.wheel[N]=self.wheel[0];
    }
    #[inline]fn ports(&self,angle:f32)->Ports{
        let x=angle*2.;
        let j=(x as usize).min(N-1);let z=x-j as f32;
        let a=self.wheel[j];let b=self.wheel[j+1];
        Ports{v:a.v+z*(b.v-a.v),intake:a.intake+z*(b.intake-a.intake),exhaust:a.exhaust+z*(b.exhaust-a.exhaust)}
    }
    // Signed mass carried from a to b during dt. The mass restriction
    // prevents draining an upstream finite volume in one explicit step.
    #[inline]fn flow(&self,a:Stream,b:Stream,area_dt:f32,max_out:f32,max_in:f32)->Charge{
        let (up,down,limit,sign)=if a.p>b.p{(a,b,max_out,1.)}else{(b,a,max_in,-1.)};
        let z=((up.p-down.p)/up.p).clamp(0.,1.).sqrt();
        let dm=(area_dt*up.p*up.inv_speed*interp(&self.mach,z)).min(0.17*limit);
        Charge::from(up,sign*dm)
    }
    // Returning pressure sees the acoustic impedance of the same pipe
    // that generated the outbound pulse. Couple the change of nozzle flow
    // implicitly. A secant admittance k gives dq = k dp / (1 + Z k).
    // This bounds the gain to 1/Z near equal pressures and allows reversal.
    #[inline]fn reflected(&self,a:Stream,b:Stream,adt:f32,ma:f32,mb:f32,dp:f32,z:f32)->Charge{
        let base=self.flow(a,b,adt,ma,mb);
        if dp.abs()<0.001{return base}
        let mut out=b;out.p+=dp;
        let d=self.flow(a,out,adt,ma,mb).dm-base.dm;
        let mass=base.dm+d/(1.+z*(d/dp).abs());
        Charge::from(if mass>=0.{a}else{b},mass)
    }
}
#[derive(Clone,Copy,Default)]
struct Piston{
    charge:Gas, v:f32, angle:f32, start:f32, duration:f32, burned:f32,
    energy:f32, reactants:f32, last_p:f32, ignition:f32, heat:f32,
}
#[derive(Clone,Copy,Default)]
struct Sample{
    ports:[f32;SINDEX],waves:[f32;SINDEX],jet:[f32;2],train:f32,intake:f32,burn:f32,wall:f32,mechanical:f32,
    flow:f32,tail:[f32;2],inlet:f32,work:f32,load:f32,
}
#[derive(Clone,Copy,Default)]
struct Operating {
    rpm:f32,throttle:f32,boost:f32,fire:f32,air_k:f32,ambient:f32,
}
impl Operating {
    fn initial(s:Spec)->Self{Self{rpm:s.idle,throttle:0.,boost:0.,fire:1.,air_k:294.,ambient:ATM}}
}
struct GasEngine{
    bank:[Gas;2], plenum:Gas, cyl:[Piston;SINDEX],
    table:Table,s:Spec,seed:u32, step:u64, firing:[u64;SINDEX],
    states:[f32;16], guarded:u32, fuel_j:f64,work_j:f64,
    input_kg:f64, output_kg:f64, energy_in:f64, energy_out:f64,wall_j:f64,
    floor:f32,throat:f32,in_vol:f32,out_vol:f32,
    // Delayed small-signal port pressure from the waveguides.
    returns:[f32;SINDEX], induction:f32, impedance:f32,
}
fn random(seed:&mut u32)->f32{*seed=seed.wrapping_mul(1664525).wrapping_add(1013904223);((*seed>>9)as f32)*(1./4194304.)-1.}
fn wrap(angle:f32)->f32{if angle>=720.{angle-720.}else{angle}}

impl GasEngine {
    fn init(&mut self,id:usize){
        let s=ENGINES[id];self.table.init(s);
        self.s=s; self.seed=1389836+id as u32*113;
        self.guarded=0;self.step=0;self.firing=[0;8];
        self.energy_in=0.;self.energy_out=0.;self.wall_j=0.;self.fuel_j=0.;self.work_j=0.;
        self.input_kg=0.;self.output_kg=0.;self.returns=[0.;8];self.induction=0.;self.impedance=0.;
        let volume=s.volume()*s.count as f32;
        self.in_vol=volume*0.88;
        self.out_vol=volume*0.94/s.headers()as f32;
        self.throat=volume*0.89; // effective area in m², scaled per displacement
        self.floor=0.0096*(s.idle/850.);
        let p=if s.diesel{ATM}else{0.36*ATM};
        self.plenum=Gas::at(p,309.,self.in_vol,1.);
        self.bank=[Gas::at(ATM,617.,self.out_vol,0.);2];
        for j in 0..s.count{
            let angle=wrap(720.-j as f32*720./(s.count as f32));
            let v=self.table.ports(angle).v;
            let closed=angle>=540.;
            let exp=angle<360.;
            let ratio=if closed{self.table.ports(540.).v/v}else{1.};
            let t=if exp{716.}else{334.*ratio.powf(GAMMA-1.)};
            let press=if exp{ATM}else{p*ratio.powf(GAMMA)};
            let charge=Gas::at(press,t,v,if exp{0.}else{1.});
            self.cyl[j]=Piston{angle,charge,v,last_p:press,..Piston::default()};
        }
    }
    fn mass(&self)->f64{
        self.cyl[..self.s.count].iter().map(|x|x.charge.m as f64).sum::<f64>()+self.plenum.m as f64+self.bank.iter().map(|x|x.m as f64).sum::<f64>()
    }
    fn stored(&self)->f64{
        self.cyl[..self.s.count].iter().map(|x|x.charge.e as f64).sum::<f64>()+self.plenum.e as f64+self.bank.iter().map(|x|x.e as f64).sum::<f64>()
    }
    #[inline]fn advance(&mut self,op:Operating,dt:f32)->Sample{
        let s=self.s;
        let mut src=Sample::default();
        self.step+=1;
        let deg=6.*op.rpm*dt;
        let t=op.throttle;
        let map=op.ambient*(1.+s.boost*op.boost);
        let after=op.air_k*(1.+0.106*op.boost*s.boost);
        let free=Stream{p:op.ambient,t:op.air_k,inv_speed:1./(R*op.air_k).sqrt(),fraction:0.};
        let supply=Stream{p:map,t:after,inv_speed:1./(R*after).sqrt(),fraction:1.};
        let opening=if s.diesel{0.87+0.12*t}else{self.floor+(1.-self.floor)*t*(0.24+0.76*t)};
        let f=self.table.flow(supply,self.plenum.stream(self.in_vol),self.throat*opening*dt,1.,self.plenum.m);
        self.plenum.add(f);
        self.input_kg+=f.dm as f64;self.energy_in+=f.h as f64;src.inlet=f.dm/dt;
        let input=self.plenum.stream(self.in_vol);
        let intake_dp=-self.induction.clamp(-0.12*input.p,0.12*input.p);
        let zdt=self.impedance/dt;
        let mut out=[Stream::default();2];
        for (b,st)in out.iter_mut().enumerate().take(s.headers()){
            let area=0.86*self.throat/(s.headers()as f32*(1.+0.86*s.boost));
            let f=self.table.flow(self.bank[b].stream(self.out_vol),free,area*dt,self.bank[b].m,1.);
            self.bank[b].remove(f);
            self.output_kg+=f.dm as f64;self.energy_out+=f.h as f64;
            src.tail[b]=f.dm/dt;
            *st=self.bank[b].stream(self.out_vol);
            let cooling=(st.t-465.).max(0.)*dt*8.9;
            self.bank[b].heat(-cooling);
            src.wall+=cooling;
        }
        let mut peak=0f32;
        let mut acc=[Charge::default();2];
        let mut used=Charge::default();
        let table=&self.table;
        for j in 0..s.count{
            let b=s.bank(j);let c=&mut self.cyl[j];
            let old=c.angle;let next=wrap(old+deg);c.angle=next;
            let port=table.ports(wrap(old+deg*0.5));
            let vol=table.ports(next).v;
            src.work+=c.charge.move_wall(c.v,port.v);
            if port.intake>0. || port.exhaust>0.{
                let inside=c.charge.stream(port.v);
                if port.intake>0.{
                    let f=table.reflected(input,inside,port.intake*dt,self.plenum.m,c.charge.m,intake_dp.clamp(-0.5*inside.p,inside.p),0.5*zdt);
                    c.charge.add(f);used.dm+=f.dm;used.fresh+=f.fresh;used.h+=f.h;
                    src.intake+=f.dm/dt;
                }
                if port.exhaust>0.{
                    let runner=out[b];let dp=self.returns[j].clamp(-0.30*runner.p,0.45*runner.p);
                    let f=table.reflected(inside,runner,port.exhaust*dt,c.charge.m,self.bank[b].m,dp,zdt);
                    c.charge.remove(f);acc[b].dm+=f.dm;acc[b].fresh+=f.fresh;acc[b].h+=f.h;
                    src.ports[j]=f.dm/dt;src.flow+=src.ports[j];
                    // Keep the signed mass for the energy and flow meters.
                    // The *radiated* pressure source depends on thermal
                    // expansion and pressure head. The reciprocal pumping
                    // stroke does less acoustic work than hot blowdown.
                    let release=((inside.t-484.)/784.).clamp(0.,1.32);
                    let head=((inside.p-runner.p)/inside.p.max(10.)).clamp(0.,1.);
                    let speed=(head*(2.-head)).sqrt();
                    let jet=src.ports[j].max(0.)*speed;
                    src.jet[b]+=jet*release;
                    let idle=1.-((op.rpm-s.idle)/(0.18*s.red)).clamp(0.,1.);
                    src.waves[j]=(0.145+0.32*idle)*src.ports[j]+jet*(0.16+1.05*release);
                }
            }
            // Freeze one event after the intake closes. Advance and duration
            // vary with engine speed, charge and cycle variability. Freezing
            // prevents a pedal step from burning part of a charge twice.
            if old<646. && next>=646.{
                let load=(input.p/op.ambient).clamp(0.1,1.9);
                let rev=(op.rpm/s.red).clamp(0.,1.12);
                let variation=random(&mut self.seed);
                let advance=if s.diesel{6.+6.0*rev}else{
                    15.+rev*18.+(1.-load)*6.0-3.0*op.boost};
                c.start=720.-advance+variation*(1.67-0.84*t);
                c.duration=if s.diesel{34.+12.*rev+17.*t}else{41.+rev*17.+8.*(1.-t)+1.1*variation};
                c.burned=0.;
                let filling=if s.diesel{(0.064+0.697*t)*(1.-0.55*(op.rpm/(s.idle*2.)-1.).clamp(0.,1.)*(1.-t))}else{1.};
                let overrun=if !s.diesel&&op.rpm>s.idle*1.8&&t<0.008{0.}else{1.};
                let cycle=filling*op.fire*overrun;
                c.reactants=c.charge.fresh.max(0.)*cycle;
                let joules=if s.diesel{2.81e6}else{2.72e6};
                let effectiveness=if s.diesel{0.89}else{0.884+(0.04*t)-0.025*op.boost};
                c.energy=c.reactants*joules*effectiveness*(1.+variation*(0.049-0.026*t));
                c.ignition=if c.energy>0.001{1.}else{0.};
            }
            c.heat=0.;
            // Closing of inlet and outlet valves excites a short
            // mechanical pulse. Integrate exactly one impulse per event.
            for event in [360.+s.cams[3],540.+s.cams[1]]{
                if old<event && next>=event{
                    src.train+=(op.rpm/4200.).min(1.8)*(0.73+0.47*op.throttle)/(dt*24000.);
                }
            }
            let since=if next>600.{next-c.start}else{next+720.-c.start};
            if c.burned<1. && c.energy>0. && since>=0. {
                let z=(since/c.duration).min(1.);
                let new=if s.diesel{
                    // Pilot and main injections share one fuel budget.
                    0.16*interp(&table.pilot,(z*3.5).min(1.))+0.84*interp(&table.burn,((z-0.16)/0.84).clamp(0.,1.))
                }else{interp(&table.burn,z)};
                if c.burned==0. && c.ignition>0. && new>0.{self.firing[j]+=1;}
                let delta=(new-c.burned).max(0.);
                c.burned=if z>=1.{1.}else{new};
                c.charge.fresh=(c.charge.fresh-c.reactants*delta).max(0.);
                c.heat=c.energy*delta;c.charge.heat(c.heat);
                src.burn+=c.heat;
            }
            // Effective lumped wall, variable exposed liner area, heat
            // transfer increases with load, pressure and piston speed.
            let head=0.5*PI*s.bore*s.bore*1e-6;
            let area=head+4000.*port.v/s.bore;
            let pc=c.charge.p(port.v);
            let htc=(56.+0.025*op.rpm)*(pc/ATM).max(0.01).sqrt();
            let heat=area*htc*(c.charge.t()-424.)*dt;
            c.charge.heat(-heat);src.wall+=heat;
            src.work+=c.charge.move_wall(port.v,vol);c.v=vol;
            let pressure=c.charge.p(vol);
            src.mechanical+=pressure-c.last_p;c.last_p=pressure;
            peak=peak.max(pressure);
            if !(pressure>1. && pressure.is_finite() && c.charge.t()>1. && c.charge.m>0.) {
                self.guarded+=1;
                c.charge=Gas::at(ATM,430.,vol,0.);c.energy=0.;c.last_p=ATM;
            }
        }
        self.plenum.remove(used);
        for (b,f)in acc.into_iter().enumerate().take(s.headers()){self.bank[b].add(f)}
        self.work_j+=src.work as f64;self.fuel_j+=src.burn as f64;self.wall_j+=src.wall as f64;
        src.load=input.p/op.ambient;
        let c=self.cyl[0];
        self.states=[c.angle,c.v,c.last_p,c.charge.t(),c.charge.m,c.charge.fresh,src.ports[0],c.heat/dt,input.p,
            out[0].p,out[0].t,src.intake,src.flow,src.work/dt,peak,src.inlet];
        src
    }
}
