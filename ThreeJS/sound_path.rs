// Bidirectional travelling pressure waves. All paths use fractional sample
// delays. At each lossless junction pressure is common and volume flow sums
// to zero. Lengths and area ratios describe a reduced, not measured, exhaust.
const LINE:usize=1024;
#[inline]fn blend(a:f32,b:f32,t:f32)->f32{a+(b-a)*t}
#[inline]fn coeff(hz:f32,fs:f32)->f32{1.-(-TAU*hz/fs).exp()}
#[derive(Clone,Copy,Default)]
struct One {last:f32}
impl One{
    fn lp(&mut self,x:f32,k:f32)->f32{self.last+=k*(x-self.last);self.last}
    fn hp(&mut self,x:f32,k:f32)->f32{x-self.lp(x,k)}
}
#[derive(Clone,Copy,Default)]
struct Mode {x:f32,y:f32,co:f32,si:f32,damp:f32}
impl Mode{
    fn set(&mut self,hz:f32,q:f32,fs:f32){
        (self.si,self.co)=(TAU*hz/fs).sin_cos();self.damp=(-PI*hz/(fs*q)).exp();
    }
    fn tick(&mut self,force:f32)->f32{
        let x=(self.x*self.co+self.y*self.si)*self.damp;
        self.y=(self.y*self.co-self.x*self.si)*self.damp+force*(1.-self.damp);
        self.x=x;x
    }
}
struct Line {data:[f32;LINE],cursor:usize,dist:f32,lp:One,loss:f32,bw:f32}
impl Line {
    fn init(&mut self,fs:f32,delay:f32,loss:f32,hz:f32){
        self.cursor=0;self.data.fill(0.);self.dist=(delay*fs).clamp(1.,(LINE-2)as f32);
        self.lp=One::default();self.loss=loss;self.bw=coeff(hz,fs);
    }
    #[inline]fn shift(&mut self,x:f32){
        self.data[self.cursor]=self.lp.lp(x,self.bw)*self.loss;
        self.cursor=(self.cursor+1)&(LINE-1);
    }
    #[inline]fn value(&self)->f32{
        let a=self.dist as usize;
        let j=self.cursor.wrapping_sub(a)&(LINE-1);
        blend(self.data[j],self.data[j.wrapping_sub(1)&(LINE-1)],self.dist-a as f32)
    }
}
struct Tube{front:Line,back:Line,nominal:f32}
impl Tube{
    fn init(&mut self,length:f32,speed:f32,fs:f32,loss:f32,lp:f32){
        self.nominal=length*fs/speed;
        self.front.init(fs,length/speed,loss,lp);
        self.back.init(fs,length/speed,loss,lp);
    }
    fn set_length(&mut self,scale:f32,k:f32){
        self.front.dist=blend(self.front.dist,(self.nominal*scale).clamp(1.,(LINE-2)as f32),k);
        self.back.dist=self.front.dist;
    }
}
#[inline]fn junction(x:f32,y:f32,r:f32)->(f32,f32){
    // r=Y2/Y1 with acoustic admittance Y=A/(rho*c)
    let p=2.*(x+r*y)/(1.+r);
    (p-x,p-y)
}
struct Exhaust{
    down:Tube,can:Tube,tail:Tube,terminal:One,dc:One,smooth:One, area:f32,
    split:f32,radiation:f32,low:f32,high:f32,end:f32,
}
impl Exhaust{
    fn init(&mut self,s:Spec,fs:f32){
        let short=(s.can-1.).max(0.);
        let turbo=s.boost>0. && s.runners[1]<0.79;
        self.split=s.can;
        self.area=(s.count/s.headers())as f32*0.49+0.47;
        self.down.init(s.runners[2],555.,fs,if turbo{0.72}else{0.945},if turbo{1650.}else{7250.});
        self.can.init((0.09+0.084*short).min(0.51),498.,fs,0.975-0.04*short,6100./(1.+0.22*short));
        self.tail.init(s.runners[3],447.,fs,0.955-short*0.016,5200.-300.*short);
        self.terminal=One::default(); self.smooth=One::default();self.dc=One::default();
        self.low=coeff(1540.+580./s.can,fs);self.high=coeff(32.,fs);
        self.radiation=coeff(4100.,fs);self.end=0.;
    }
    fn step(&mut self,inc:f32)->f32{
        let (p,q)=junction(self.down.front.value(),self.can.back.value(),self.split);
        let (r,z)=junction(self.can.front.value(),self.tail.back.value(),1./self.split);
        let open=self.tail.front.value();
        // Negative pressure reflection at the open end. Radiation loss
        // increases with frequency. Radiate the remaining AC pressure.
        let reflection=-0.912*self.terminal.lp(open,self.low);
        self.down.front.shift(inc);self.down.back.shift(p);
        self.can.front.shift(q);self.can.back.shift(r);
        self.tail.front.shift(z);self.tail.back.shift(reflection);
        self.end=self.smooth.lp(self.dc.hp(open+reflection,self.high),self.radiation);
        self.end
    }
}
#[derive(Default,Clone,Copy)]
struct Mix {inlet:f32,left:f32,right:f32,metal:f32,turbo:f32}
struct SoundPath{
    runners:[Tube;8], line:[Exhaust;2],duct:Tube,
    direct:[One;8],actuator:One,intake:One,suction:One,lip:One,metal:Mode,
    rpm_lp:One,valvetrain:Mode,blades:Mode,noise:u32,
    fs:f32, slow:f32,lp:f32,noiselp:f32,step:usize,turbo_phase:f32,boost:f32,
    charge_lp:One,delta:f32,bank_unequal:f32,
    acoustic_z:f32, jet:[One;2],disturb:[One;2], grit:[One;2], boom:[Mode;2], noise_floor:f32, roar:f32, case:f32,
}
impl SoundPath{
    fn init(&mut self,s:Spec,fs:f32){
        for j in 0..s.count{self.runners[j].init(s.pipe_length(j),578.,fs,0.935,9800.);}
        for p in &mut self.line{p.init(s,fs)}
        self.duct.init(s.runners[0],351.,fs,0.917,6300.);
        self.direct=[One::default();8];self.actuator=One::default();self.intake=One::default();
        self.suction=One::default();self.lip=One::default();self.rpm_lp=One::default();
        self.metal=Mode::default();self.valvetrain=Mode::default();self.blades=Mode::default();
        self.metal.set(s.block,5.2,fs);self.valvetrain.set(s.block*1.739,4.6,fs);
        self.blades.set(if s.boost>0.{2600.}else{1250.},2.6,fs);
        self.noise=183103;self.slow=coeff(18.,fs);self.lp=coeff(3110.,fs);
        self.noiselp=coeff(1810.,fs);self.fs=fs;self.step=0;self.turbo_phase=0.;self.boost=0.;
        self.charge_lp=One::default();self.delta=0.;self.bank_unequal=0.;
        // Characteristic pressure per kg/s of alternating mass flow.
        let port_diameter=(0.448*s.bore*0.001).clamp(0.032,0.056);
        self.acoustic_z=566./(PI*0.25*port_diameter*port_diameter);
        self.jet=[One::default();2];self.grit=[One::default();2];self.disturb=[One::default();2];
        self.noise_floor=coeff(145.+13.*s.can,fs);
        self.roar=coeff(if s.boost>0.{1280.}else{1970.},fs);
        self.case=coeff(42.,fs);
        self.boom=[Mode::default();2];
        for j in 0..2{
            self.boom[j].set((396./(4.*s.runners[3])).clamp(53.,187.)*(1.+j as f32*0.027),2.1,fs)
        }
    }
    fn step(&mut self,gas:&mut GasEngine,op:Operating,a:Sample)->Mix{
        let s=gas.s;
        gas.impedance=self.acoustic_z;
        if self.step&63==0{
            // Move the propagation time slowly with mean exhaust temperature.
            let c=(GAMMA*R*gas.states[10].clamp(400.,1400.)).sqrt();
            let scale=(578./c).clamp(0.79,1.29);
            let k=(64./(0.24*self.fs)).min(1.);
            for j in 0..s.count{self.runners[j].set_length(scale,k)}
            for b in 0..s.headers(){
                let pipe=&mut self.line[b];
                pipe.down.set_length(scale,k);pipe.can.set_length(0.7+0.3*scale,k);pipe.tail.set_length(0.8+0.2*scale,k);
            }
        }
        self.step=self.step.wrapping_add(1);
        let mut mix=Mix::default();
        let mut sum=[0.;2];
        let mut n=[0f32;2];
        let mut input=[0.;8];
        let noise=random(&mut self.noise);
        for j in 0..s.count{
            let b=s.bank(j);
            let head=&mut self.runners[j];
            let return_p=head.back.value();
            gas.returns[j]=return_p*0.42;
            let direct=self.direct[j].hp(a.waves[j],self.slow)*self.acoustic_z;
            // A closed port reflects pressure. Opening the valve absorbs
            // part of the returning wave while supplying the next pulse.
            let rho=0.73-0.43*(a.ports[j].abs()*9.).min(1.);
            input[j]=head.front.value();sum[b]+=input[j];n[b]+=1.;
            let pulsation=direct*(1.+0.128*random(&mut self.noise));
            head.front.shift(pulsation+return_p*rho);
        }
        let mut wave=[0.;2];let mut emitted=[0.;2];
        for b in 0..s.headers(){
            let exh=&mut self.line[b];
            let returning=exh.down.back.value();
            let p=2.*(sum[b]+returning*exh.area)/(n[b]+exh.area);
            wave[b]=p;emitted[b]=exh.step(p-returning);
        }
        for j in 0..s.count{self.runners[j].back.shift(wave[s.bank(j)]-input[j])}
        let kgscale=1./(s.volume()*s.count as f32*1000.).sqrt();
        // Relative microphone placement for the three layouts. A pair
        // of separate tailpipes is mixed at the virtual listener. Account
        // for energy divided between the two banks before panning.
        let mic=if s.count==8{
            if s.boost>1.{1.24}else if s.can<2.1{4.05}else{3.25}
        }else if s.count==6{
            if s.banks==0&& !s.diesel{3.13}else{1.91}
        }else{0.98};
        let level=0.000144*kgscale*(0.79+0.28*s.can)*mic;
        let mut bus=[0.;2];
        for b in 0..s.headers(){
            // Unsteady flow excites a short broadband burst. Its energy
            // follows the predicted positive hot flow, never road speed.
            let activity=self.jet[b].lp(a.jet[b],self.case);
            let grit=self.grit[b].hp(random(&mut self.noise),self.noise_floor);
            let turbulent=self.disturb[b].lp(grit,self.roar)*(0.46*activity+0.54*a.jet[b]);
            let pipe=emitted[b]*level;
            let body=self.boom[b].tick(pipe);
            bus[b]=pipe+body*0.42+turbulent*kgscale*mic.sqrt()*0.53;
        }
        mix.left=bus[0];mix.right=bus[s.headers()-1];
        // The induction source is suction through the running valves, with
        // a distinct path, open-end reflection and air-box restriction.
        let lip=self.duct.front.value();
        let back=self.duct.back.value();
        let local=self.suction.hp(a.intake,self.slow);
        let inflow=self.intake.hp(a.inlet,self.slow);
        let excite=-(0.72*local+0.45*inflow)*self.acoustic_z*0.235;
        let bounced=-0.822*self.lip.lp(lip,self.noiselp);
        self.duct.front.shift(excite+0.72*back);
        self.duct.back.shift(bounced);
        gas.induction=0.34*back;
        let gas_noise=noise*(a.inlet.abs()+a.intake.abs());
        mix.inlet=self.actuator.lp(lip+bounced,self.lp)*kgscale*0.000056*(0.39+0.61*op.throttle)*mic.sqrt()
              +0.027*self.blades.tick(gas_noise)*kgscale;
        let knock=self.rpm_lp.hp(a.mechanical,self.slow);
        let burn_energy=a.burn*kgscale;
        let vibration=self.metal.tick(knock*1.0e-6);
        let seat=self.valvetrain.tick((0.0032*burn_energy+knock*4.2e-7+a.train*0.31)*(1.+0.62*noise));
        mix.metal=(vibration+seat)*if s.diesel{1.53}else{0.74};
        if s.boost>0.{
            self.boost+=((op.boost*s.boost).max(0.)-self.boost)*(12./self.fs);
            let accel=self.charge_lp.lp(noise,self.lp);
            let turbine=if s.runners[1]>0.79{op.rpm*0.139}else{620.+self.boost.sqrt()*1410.};
            self.turbo_phase=(self.turbo_phase+turbine/self.fs).fract();
            let surge=(self.boost*(1.-op.throttle)).min(1.);
            mix.turbo=(TAU*self.turbo_phase).sin()*0.008*self.boost+(0.017*self.boost+0.081*surge)*accel;
        }
        mix
    }
}
