// Each sound bank is generated from the simulated motor at six speeds
// and three loads. Opponents use the steady 720-degree response while
// the player has a continuously integrated, transient gas path.
const VOICE_N:usize=512;
const VOICE_RPM:usize=6;
const VOICE_LOAD:usize=3;
const VOICE_LEN:usize=17*VOICE_N*VOICE_RPM*VOICE_LOAD;
#[cfg(not(make_voice_bank))]
static RESPONSES:&[u8;VOICE_LEN*2]=include_bytes!("voice-bank.bin");
#[cfg(make_voice_bank)]
static RESPONSES:&[u8;VOICE_LEN*2]=&[0;VOICE_LEN*2];

fn rates(id:usize)->[f32;VOICE_RPM]{
    let s=ENGINES[id];
    [s.idle,0.28*s.red,0.47*s.red,0.67*s.red,0.86*s.red,1.025*s.red]
}
const POWER:[f32;3]=[0.,0.37,1.];
fn between<const M:usize>(x:f32,table:[f32;M])->(usize,f32){
    let mut j=0;while j<M-2 && x>table[j+1]{j+=1}
    (j,((x-table[j])/(table[j+1]-table[j])).clamp(0.,1.))
}
#[inline]fn voice_sample(p:usize,k:usize)->f32{
    let n=(p+k)*2;
    i16::from_le_bytes([RESPONSES[n],RESPONSES[n+1]])as f32*(1./32768.)
}
#[inline]fn point_sample(p:usize,k:usize,b:f32)->f32{
    blend(voice_sample(p,k),voice_sample(p,(k+1)&(VOICE_N-1)),b)
}
#[derive(Default,Clone,Copy)]
struct Neighbour{
    key:usize, index:usize,phase:f32, advance:f32,target:f32,
    gain:[f32;2], goal:[f32;2],wall:One,amount:f32,rate:f32,mix:[f32;2],
    turn:f32,fulfil:f32,ran:bool,
}
impl Neighbour{
    fn follow(&mut self,slot:usize,u:&[f32],volume:f32,reverse:bool,air:f32,fs:f32){
        // Data row contains id, rpm, throttle, ignition, pan, range,
        // relative radial velocity and boost. Positions are circuit-relative.
        let id=(u[0] as usize).min(16);let s=ENGINES[id];
        let dist=clamp_value(u[5],2.,2000.,2000.);
        let rpm=clamp_value(u[1],s.idle,s.red*1.07,s.idle);
        let live=dist<115. && volume>0. && u[1]>1.;
        if !live{
            self.goal=[0.;2];return;
        }
        let pan=clamp_value(u[4],-0.99,0.99,0.)*if reverse{-1.}else{1.};
        let radial=clamp_value(u[6],-105.,105.,0.);
        let speed=(1.40*R*air).sqrt();
        let doppler=speed/(speed+radial);
        self.target=rpm*(VOICE_N as f32/(120.*fs))*doppler;
        if !self.ran||self.key!=id{
            *self=Self{key:id,phase:(((slot+2)*137)%VOICE_N)as f32,advance:self.target,target:self.target,
                turn:coeff(8.,fs),fulfil:coeff(9.,fs),ran:true,..Self::default()};
        }
        let (row,a)=between(rpm,rates(id));
        let (load,b)=between(clean(u[2]),POWER);
        self.index=((id*VOICE_RPM+row)*VOICE_LOAD+load)*VOICE_N;
        self.mix=[a,b];
        let vacuum=1.-smooth((dist-69.)/44.);
        // Soft falloff near the listener, short atmospheric HF rolloff.
        let level=0.435*volume*(4.62/(dist+3.14))*vacuum*(0.29+0.71*clean(u[3]));
        self.goal=[level*(1.-pan).sqrt(),level*(1.+pan).sqrt()];
        self.amount=coeff(5200./(1.+0.035*dist),fs);
    }
    #[inline]fn render(&mut self,lane:&mut [f32;2]){
        if self.goal==[0.;2]&&self.gain[0]+self.gain[1]<0.00008{
            self.ran=false;return
        }
        let x=self.phase;let k=x as usize;let b=x-k as f32;
        let p=self.index;
        let f=|offset:usize|blend(point_sample(offset,k,b),point_sample(offset+VOICE_N,k,b),self.mix[1]);
        let raw=blend(f(p),f(p+VOICE_LOAD*VOICE_N),self.mix[0]);
        let value=self.wall.lp(raw,self.amount);
        self.advance+=self.turn*(self.target-self.advance);
        self.phase+=self.advance;
        if self.phase>=VOICE_N as f32{self.phase-=VOICE_N as f32;}
        for n in 0..2{
            self.gain[n]+=self.fulfil*(self.goal[n]-self.gain[n]);
            lane[n]+=self.gain[n]*value;
        }
    }
}
