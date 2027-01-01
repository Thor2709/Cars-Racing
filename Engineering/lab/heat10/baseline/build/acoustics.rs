// Local Rust signal processor. One instance owns the entire player's
// induction, cylinder, exhaust and tyre network. Fixed memory. No network
// work, allocation or locking in audio_generate(). Values are SI units.
#![allow(static_mut_refs)]
#![allow(dead_code)]
include!("gas.rs");
include!("sound_path.rs");
include!("contact_sound.rs");
const BLOCK:usize=512;
const PARAMS:usize=112;
include!("traffic_sound.rs");
include!("compile_voices.rs");
struct Acoustic {
    gas:GasEngine, pipe:SoundPath, shoes:[Shoe;4],rivals:[Neighbour;7],
    id:usize, rate:f32, decimate:usize, index:usize, n:u64,
    op:Operating,goal:Operating,
    now:Sample,prev:Sample, norm:f32, damp:f32, respond:f32, pedal:f32,rev_k:f32,
    seed:u32,volume:f32,wheels:f32,motor:f32,view:f32,
    fade:f32, buffer:[f32;2*BLOCK],diag:[f32;32],dc:[One;2],air:One,wind:f32,high:f32,
}
fn clamp_value(x:f32,lo:f32,hi:f32,f:f32)->f32{if x.is_finite(){x.clamp(lo,hi)}else{f}}
fn clean(x:f32)->f32{clamp_value(x,0.,1.,0.)}
#[inline]fn to_pcm(x:f32)->f32{
    if !x.is_finite(){return 0.}
    // Mild saturating transducer. Unity slope near silence and strict
    // protection above full scale. No peak-following gain pumping.
    let z=x.clamp(-3.,3.);
    z*(27.+z*z)/(27.+9.*z*z)*0.96
}
fn sample_between(a:Sample,b:Sample,k:f32)->Sample{
    Sample{
        ports:std::array::from_fn(|i|blend(a.ports[i],b.ports[i],k)),
        waves:std::array::from_fn(|i|blend(a.waves[i],b.waves[i],k)),
        jet:std::array::from_fn(|i|blend(a.jet[i],b.jet[i],k)),
        train:blend(a.train,b.train,k),
        intake:blend(a.intake,b.intake,k),inlet:blend(a.inlet,b.inlet,k),
        burn:blend(a.burn,b.burn,k),mechanical:blend(a.mechanical,b.mechanical,k),
        ..b
    }
}
impl Acoustic{
    fn init(&mut self,car:usize,rate:f32){
        self.id=car;self.gas.init(car);let s=ENGINES[car];
        self.rate=rate;self.pipe.init(s,rate);
        self.decimate=(rate/24000.).round().clamp(1.,8.)as usize;
        self.index=0;self.n=0;self.seed=51213234;
        self.op=Operating::initial(s);self.goal=self.op;
        self.norm=1./(self.decimate as f32);
        let fs=rate*self.norm;
        self.damp=coeff(12.,fs);self.pedal=coeff(25.,fs);
        self.respond=coeff(15.,fs);self.rev_k=coeff(13.,fs);
        self.prev=Sample::default();self.now=self.prev;
        self.fade=0.;self.dc=[One::default();2];self.air=One::default();self.wind=0.;
        self.rivals=[Neighbour::default();7];self.shoes=[Shoe::default();4];self.high=coeff(22.,rate);
        self.view=0.;self.volume=0.;self.motor=0.;self.wheels=0.;
    }
    fn render(&mut self,u:&[f32;PARAMS],length:usize){
        let car=(u[0]as usize).min(16);
        if car!=self.id{self.init(car,self.rate)}
        let s=self.gas.s;
        self.goal=Operating{
            rpm:clamp_value(u[1],s.idle*0.6,s.red*1.09,s.idle),
            throttle:clean(u[2]),boost:clean(u[3]),fire:clean(u[4]),
            air_k:clamp_value(u[5],243.,329.,294.),ambient:clamp_value(u[6],75000.,110000.,ATM)};
        let speed=clamp_value(u[7],-110.,110.,0.);
        let motor=clean(u[8]);let tyres=clean(u[9]);let cabin=clean(u[10]);
        let volume=clean(u[11]);let dt=length as f32/self.rate;
        for (i,t)in self.shoes.iter_mut().enumerate(){
            let a=12+i*8;
            let c=Slip{sliding:clamp_value(u[a],0.,180.,0.),loss:clamp_value(u[a+1],0.,5e5,0.),
                load:clamp_value(u[a+2],0.,5e4,0.),rubbing:clean(u[a+3]),wear:clean(u[a+4]),
                tread_c:clamp_value(u[a+5],-60.,280.,25.),water:clean(u[a+6]),rough:clean(u[a+7])};
            t.target(c,speed,self.rate,i,car,dt);
        }
        for j in 0..7{self.rivals[j].follow(j,&u[48+j*8..56+j*8],clean(u[44]),u[45]>0.,self.goal.air_k,self.rate)}
        if self.n==0{self.op=self.goal;}
        let fade_k=1./(0.015*self.rate);
        let gust=0.028*(speed/52.).powi(2).min(3.);
        let mut energy=[0.;6];let mut max=0f32;
        for i in 0..length{
            if self.index==0{
                self.op.rpm=blend(self.op.rpm,self.goal.rpm,self.rev_k);
                self.op.throttle=blend(self.op.throttle,self.goal.throttle,self.pedal);
                self.op.boost=blend(self.op.boost,self.goal.boost,self.damp);
                self.op.fire=self.goal.fire;self.op.ambient=self.goal.ambient;self.op.air_k=self.goal.air_k;
                self.prev=self.now;self.now=self.gas.advance(self.op,self.decimate as f32/self.rate);
            }
            self.index+=1;
            let src=sample_between(self.prev,self.now,self.index as f32*self.norm);
            if self.index==self.decimate{self.index=0}
            let sound=self.pipe.step(&mut self.gas,self.op,src);
            let mut pair=[0f32;2];
            let mut traffic=[0.;2];
            for r in &mut self.rivals{r.render(&mut traffic)}
            for (j,t)in self.shoes.iter_mut().enumerate(){pair[j&1]+=t.step(random(&mut self.seed))}
            self.motor+=fade_k*(motor-self.motor);
            self.wheels+=fade_k*(tyres-self.wheels);
            self.volume+=fade_k*(volume-self.volume);
            self.view+=fade_k*(cabin-self.view);
            self.wind+=fade_k*(gust-self.wind);
            let hiss=self.air.lp(random(&mut self.seed),0.138)*self.wind;
            // A fixed loudness contour at low piston speed. Do not follow short transients.
            let near_idle=1.-smooth((self.op.rpm-s.idle)/(0.18*s.red));
            let contour=1.+4.85*near_idle*(1.-0.95*self.op.throttle);
            let exhaust=(1.-0.54*self.view)*self.motor*contour;
            let near=(sound.inlet*(0.74+0.44*self.view)+sound.metal+sound.turbo)*self.motor;
            self.fade=((self.n as f32/self.rate-0.025)/0.084).clamp(0.,1.);
            for lane in 0..2{
                let side=if lane==0{0.816*sound.left+0.184*sound.right}else{0.184*sound.left+0.816*sound.right};
                let rub=(0.79*pair[lane]+0.21*pair[1-lane])*self.wheels;
                let mix=near+exhaust*side+rub+hiss*self.wheels+traffic[lane]*(1.-0.38*self.view);
                let raw=self.dc[lane].hp(mix,self.high)*self.volume*self.fade;
                self.buffer[i*2+lane]=to_pcm(raw);
                max=max.max(raw.abs());
            }
            for (e,x) in energy.iter_mut().zip([sound.left,sound.right,sound.inlet,sound.metal,pair[0],pair[1]]){
                *e+=x*x;
            }
            self.n+=1;
        }
        self.diag[..16].copy_from_slice(&self.gas.states);
        for i in 0..6{self.diag[16+i]=(energy[i]/length as f32).sqrt()}
        self.diag[22]=self.op.rpm;self.diag[23]=self.gas.guarded as f32;
        self.diag[24]=max;self.diag[25]=self.shoes[0].freq;
        self.diag[26]=self.gas.firing.iter().sum::<u64>()as f32;
        self.diag[27]=self.n as f32/self.rate;
        self.diag[28]=self.gas.work_j as f32;self.diag[29]=self.gas.fuel_j as f32;
        self.diag[30]=self.gas.wall_j as f32;self.diag[31]=self.gas.step as f32;
    }
}
// Static storage, private to the worklet's isolated WebAssembly instance.
static mut SYNTH:Acoustic=unsafe{std::mem::zeroed()};
static mut INPUTS:[f32;PARAMS]=[0.;PARAMS];
#[no_mangle]pub unsafe extern "C" fn audio_len()->u32{PARAMS as u32}
#[no_mangle]pub unsafe extern "C" fn audio_params()->*mut f32{INPUTS.as_mut_ptr()}
#[no_mangle]pub unsafe extern "C" fn audio_meters()->*const f32{SYNTH.diag.as_ptr()}
#[no_mangle]pub unsafe extern "C" fn audio_init(rate:f32,id:u32)->u32{
    if !(16000.0..=192000.0).contains(&rate)||id>16{return 0}
    SYNTH.init(id as usize,rate);BLOCK as u32
}
#[no_mangle]pub unsafe extern "C" fn audio_generate(n:u32)->*const f32{
    if n as usize>BLOCK||n==0||SYNTH.rate==0.{return std::ptr::null()}
    SYNTH.render(&INPUTS,n as usize);
    SYNTH.buffer.as_ptr()
}
