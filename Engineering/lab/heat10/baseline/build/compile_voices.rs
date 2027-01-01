// Compile with --cfg make_voice_bank as a native executable. Write one
// integer response per catalogue, speed and load. Runtime interpolation
// has no asynchronous loading or reliance on recordings.
#[cfg(make_voice_bank)]
fn main(){
    use std::io::Write;
    let dest=std::env::args().nth(1).expect("Specify the bank output");
    let mut output=std::io::BufWriter::new(std::fs::File::create(dest).unwrap());
    let rate=48000.;
    let mut count=0;
    for id in 0..17{
        let s=ENGINES[id];
        let mut previous=[[0.;VOICE_N];VOICE_LOAD];
        for (j,rate_rpm)in rates(id).into_iter().enumerate(){
            for (l,throttle) in POWER.into_iter().enumerate(){
                // Quantise rpm by <0.1% to integrate an integer number of
                // samples per cycle, avoiding a discontinuity at the seam.
                let period=(rate*120./rate_rpm).round()as usize;
                let rpm=rate*120./period as f32;
                let mut input=[0.;PARAMS];
                input[..12].copy_from_slice(&[id as f32,rpm,throttle,throttle,1.,294.,101325.,0.,1.,0.,0.,1.]);
                let engine=unsafe{&mut SYNTH};
                engine.init(id,rate);
                let pre=(0.23*rate/period as f32).ceil().max(9.)as usize;
                let sample=7;
                let mut mean=vec![0.;period];
                for cycle in 0..pre+sample{
                    for i in (0..period).step_by(BLOCK){
                        let span=(period-i).min(BLOCK);
                        engine.render(&input,span);
                        if cycle>=pre{
                            for w in 0..span{
                                let v=0.64*engine.buffer[2*w]+0.36*engine.buffer[2*w+1];
                                mean[i+w]+=v/sample as f32;
                            }
                        }
                    }
                }
                assert_eq!(engine.gas.guarded,0);
                let off=mean.iter().sum::<f32>()/period as f32;
                // Average over the destination sample width before storing.
                let mut table=[0f32;VOICE_N];
                for i in 0..VOICE_N{
                    let mut w=0.;
                    let step=period as f32/VOICE_N as f32;
                    let mut x=i as f32*step;
                    let end=x+step;
                    while x<end{
                        let a=x as usize;
                        let y=end.min((a+1)as f32);
                        w+=(y-x)*(mean[a%period]-off);x=y;
                    }
                    table[i]=w/step;
                }
                // Align phase with the nearest lower-load response. A
                // neighbouring speed is used for alignment on the first
                // row. Circular shifts preserve the pulse intervals.
                if l>0||j>0{
                    let refv=&previous[l.saturating_sub(1)];
                    let mut best=0;let mut corr=f32::NEG_INFINITY;
                    for shift in 0..VOICE_N{
                        let mut value=0.;
                        for k in (0..VOICE_N).step_by(2){
                            value+=refv[k]*table[(k+shift)&(VOICE_N-1)];
                        }
                        if value>corr{corr=value;best=shift}
                    }
                    table.rotate_left(best);
                }
                previous[l]=table;
                for v in table{
                    assert!(v.is_finite()&&v.abs()<1.001);
                    output.write_all(&((v*32767.).round()as i16).to_le_bytes()).unwrap();
                    count+=1;
                }
            }
        }
        eprintln!("{} cylinders, slot {} complete",s.count,id);
    }
    output.flush().unwrap();
    assert_eq!(count,VOICE_LEN);
}
