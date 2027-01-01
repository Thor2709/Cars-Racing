// Frictional excitation of four individual tread elements. The sound
// source is dissipated mechanical work. A free-spinning airborne wheel
// and a loaded parked tyre both have zero available acoustic energy.
#[derive(Clone,Copy,Default)]
struct Slip {
    sliding:f32,loss:f32,load:f32,rubbing:f32,wear:f32,tread_c:f32,water:f32,rough:f32,
}
#[derive(Clone,Copy,Default)]
struct Ring {x:f32,v:f32,co:f32,si:f32}
impl Ring{
    fn set(&mut self,f:f32,fs:f32){
        (self.si,self.co)=(TAU*f.min(0.365*fs)/fs).sin_cos()
    }
    #[inline]fn step(&mut self,damping:f32,sustain:f32,seed:f32)->f32{
        // Rotate the shear state exactly in the undamped limit. Sliding
        // friction supplies negative damping around rest. A nonlinear
        // damping term limits the oscillation. Power is bounded downstream.
        let x=self.co*self.x+self.si*self.v;
        let v=self.co*self.v-self.si*self.x;
        self.x=x;
        let a2=(x*x+v*v).min(5.);
        self.v=(v*(1.-damping+sustain*(1.-a2))+seed).clamp(-2.,2.);
        x
    }
}
#[derive(Clone,Copy,Default)]
struct Shoe {
    slip:Slip,amp:f32,ring:Ring,edge:Ring,
    noise:One,rumble:One,grit:One,
    freq:f32,drive:f32,attack:f32,loaded:f32,bump:f32,
    floor:f32,damp:f32,grain:f32,factor:f32,feed:f32,
}
fn smooth(x:f32)->f32{let t=x.clamp(0.,1.);t*t*(3.-2.*t)}
impl Shoe{
    fn target(&mut self,input:Slip,v:f32,fs:f32,w:usize,car:usize,dt:f32){
        let k=(dt/0.022).clamp(0.,1.);
        let v=v.abs();
        self.slip=input;
        // A 1984 tread, single-tyre and vehicle study found onset between
        // 1.1 and 1.7 m/s. The interpolation with road speed is an estimate.
        let onset=1.1+0.6*smooth((v-5.)/37.);
        let load=smooth((input.load-30.)/940.);
        let road=smooth((v-0.18)*0.51);
        let paved=1.-0.96*input.rough.clamp(0.,1.);
        let moisture=input.water.clamp(0.,1.);
        let power=(input.loss.max(0.)/6900.).sqrt().min(1.6);
        let active=smooth((input.sliding-onset+0.28)/0.72)*smooth((input.rubbing-0.35)/0.56);
        let weight=load*paved*road;
        let work=weight*power*active;
        // Quarter-wave shear frequency, c=sqrt(G/rho). Wear thins the
        // vibrating tread, raising frequency. Modulus softens with heat.
        let sport=matches!(car,3|4|7|12|13);
        let h=(if sport{0.0081}else{0.0096})*(1.-0.59*input.wear.clamp(0.,1.));
        let g=(if sport{1.98e6}else{1.73e6})*(1.-0.0026*(input.tread_c-48.)).clamp(0.68,1.20);
        let base=(g/1120.).sqrt()/(4.*h);
        self.freq=base*[0.987,1.014,0.962,1.031][w]*(0.973+0.027*(input.load/3500.).clamp(0.,2.));
        self.ring.set(self.freq,fs);self.edge.set(self.freq*1.647,fs);
        self.drive=work*(1.-0.68*moisture);
        self.loaded=load*road;self.attack=coeff(if self.drive>self.amp{22.}else{12.},fs);
        self.damp=0.027*48000./fs;self.factor=self.damp*(1.88*active*weight).min(1.8);
        self.grain=coeff(855.+v*28.,fs);self.floor=coeff(64.+v*1.67,fs);
        self.bump=coeff(460.+11.*v,fs);
        self.feed=blend(self.feed,(input.rough*power*0.035+0.007*(1.+moisture*1.6))*self.loaded*(v/26.).min(1.65),k);
    }
    fn step(&mut self,x:f32)->f32{
        self.amp+=self.attack*(self.drive-self.amp);
        let rub=self.noise.hp(x,self.grain);
        let hiss=self.grit.lp(rub,self.bump);
        let roll=self.rumble.lp(x,self.floor);
        let seed=self.amp*0.0011*rub;
        let ring=self.ring.step(self.damp,self.factor,seed);
        let edge=self.edge.step(self.damp*1.25,self.factor*0.83,0.52*seed);
        let pressure=self.amp*(ring*0.080+edge*0.025+hiss*0.24);
        pressure+self.feed*(roll*4.4+hiss*(1.+self.slip.water*2.6))
    }
}
