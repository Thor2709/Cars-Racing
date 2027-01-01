// Nominal architecture for combustion and acoustics. Millimetres unless
// stated. The driving model remains responsible for speed and shaft load.
// See docs/Acoustics09.md for provenance. Dimensions in the last group
// (ports and pipes) are listening priors, not manufacturer measurements.
#[derive(Clone,Copy)]
struct Spec {
    count: usize,
    bore: f32, stroke: f32, cr: f32, rod: f32, // last is conrod/crank radius
    idle: f32, red: f32, boost: f32, // rpm, rpm, gauge bar at maximum fill
    diesel: bool,
    two_valve: bool,
    order: [u8;8],
    banks: u8, // bit j gives bank of the jth firing (not cylinder number)
    cams: [f32;4], // IVO before TDC, IVC after BDC, EVO before BDC, EVC after TDC
    runners: [f32;4], // intake, primary, collector, effective tail length, m
    can: f32, // effective muffler expansion area / pipe area
    block: f32, // Hz
}
const FOUR:[u8;8]=[1,3,4,2,0,0,0,0];
const SIX:[u8;8]=[1,5,3,6,2,4,0,0];
const FLAT:[u8;8]=[1,6,2,4,3,5,0,0];
const FIVE:[u8;8]=[1,2,4,5,3,0,0,0];
const LS:[u8;8]=[1,8,7,2,6,5,4,3];
const V8:[u8;8]=[1,8,4,3,6,5,7,2];
const AMG:[u8;8]=[1,5,4,8,6,3,7,2];
const fn motor(n:usize,b:f32,s:f32,c:f32,rod:f32,idle:f32,rpm:f32,bar:f32,flags:u8,order:[u8;8],banks:u8,cams:[f32;4],pipes:[f32;4],can:f32,block:f32)->Spec{
    Spec{count:n,bore:b,stroke:s,cr:c,rod,idle,red:rpm,boost:bar,diesel:flags&1!=0,two_valve:flags&2!=0,order,banks,cams,runners:pipes,can,block}
}
const ENGINES:[Spec;17]=[
    // Fictional cars use designed powertrains, including the two racing V8s.
    motor(4,86.,86.,8.6,3.30,1030.,7740.,1.52,0,FOUR,0,[12.,55.,52.,12.],[0.31,0.49,0.61,1.71],2.0,2450.),
    motor(4,86.,94.,9.0,3.23,920.,6960.,1.21,0,FOUR,0,[6.,43.,47.,6.],[0.43,0.39,0.63,2.16],3.8,1770.),
    motor(4,85.,88.,8.8,3.52,950.,8460.,1.40,0,FOUR,0,[16.,60.,59.,12.],[0.28,0.53,0.53,1.48],2.5,2930.),
    motor(8,107.95,95.25,8.6,3.64,900.,7680.,0.56,2,V8,0x96,[23.,65.,65.,23.],[0.39,0.82,0.43,1.06],1.45,1310.),
    motor(8,105.0,84.2,12.0,3.68,1120.,9060.,0.,2,V8,0x96,[29.,73.,77.,32.],[0.29,0.79,0.45,0.91],1.18,1830.),
    motor(6,96.,78.,11.3,3.65,860.,7680.,0.,0,FLAT,0x2a,[11.,51.,49.,12.],[0.38,0.51,0.37,0.88],4.2,2120.),
    motor(6,96.84,114.3,7.2,3.65,725.,5100.,0.,2,SIX,0,[5.,34.,43.,5.],[0.47,0.66,0.85,2.32],3.7,970.),
    motor(8,109.2,95.25,11.5,3.60,1020.,8220.,0.,2,V8,0x96,[25.,66.,70.,27.],[0.35,0.95,0.42,1.26],1.36,1410.),
    // Production cars, by catalogue slot. Assumptions are called out in the table.
    motor(4,100.,78.9,8.,3.81,850.,6820.,0.83,2,FOUR,0,[5.,44.,49.,4.],[0.39,0.61,0.75,2.10],4.7,1740.),
    motor(6,97.,74.4,7.,3.43,890.,6700.,0.87,2,FLAT,0x2a,[6.,51.,50.,7.],[0.36,0.65,0.52,0.79],3.35,1970.),
    motor(6,96.,92.,8.9,3.57,760.,6120.,0.,2,SIX,0,[11.,51.,55.,11.],[0.48,0.62,0.91,2.17],4.1,1460.),
    motor(8,100.,85.,9.25,3.60,820.,6500.,0.,2,V8,0x96,[20.,62.,62.,20.],[0.38,0.68,0.77,1.94],3.6,1550.),
    motor(8,89.,86.,11.3,3.53,820.,7470.,0.,0,LS,0x5a,[14.,56.,53.,13.],[0.35,0.59,0.78,1.91],3.25,2280.),
    motor(8,83.,92.,8.6,3.35,710.,7080.,1.54,0,AMG,0x5a,[4.,44.,51.,7.],[0.29,0.27,0.86,2.26],3.6,2170.),
    motor(6,84.,90.,16.5,3.44,720.,4960.,1.46,1,SIX,0,[4.,34.,45.,7.],[0.43,0.25,1.03,2.26],6.7,2750.),
    motor(5,83.,93.2,8.5,3.08,720.,6500.,1.05,0,FIVE,0,[9.,46.,49.,8.],[0.37,0.34,0.68,2.07],4.3,1925.),
    motor(8,103.25,92.,10.7,3.32,650.,6500.,0.,2,LS,0x5a,[6.,48.,58.,9.],[0.42,0.54,0.83,2.26],3.9,1680.),
];
impl Spec {
    fn volume(self)->f32{self.bore*self.bore*self.stroke*std::f32::consts::FRAC_PI_4*1e-9}
    fn headers(self)->usize{if self.banks==0{1}else{2}}
    fn bank(self,j:usize)->usize{(self.banks as usize>>j)&1}
    fn pipe_length(self,j:usize)->f32{
        // A small deterministic difference between primary lengths for
        // the actual port position. Order therefore affects arrival times.
        let number=self.order[j] as usize-1;
        let span=if self.banks==0{number}else if self.count==6||self.order==AMG{number%(self.count/2)}else{number/2};
        let unit=((self.count/self.headers()-1) as f32)*0.5;
        self.runners[1]+(span as f32-unit).abs()*0.042+(self.bank(j)as f32-0.5)*0.033
    }
}
