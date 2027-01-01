include!("gas.rs");
fn zero<T>()->Box<T>{
    // Only used for this harness's POD structs, allocated outside audio.
    unsafe{let l=std::alloc::Layout::new::<T>();let x=std::alloc::alloc_zeroed(l).cast::<T>();if x.is_null(){std::alloc::handle_alloc_error(l)}Box::from_raw(x)}
}
fn main(){
    let mut e=zero::<GasEngine>();
    println!("id,rpm,throttle,hz,peak_bar,min_k,max_k,plenum_bar,back_bar,fuel_kw,indicated_kw,indicated_nm,delta_mass_mg,delta_energy_j,firings,guards");
    for id in 0..ENGINES.len(){
      let s=ENGINES[id];
      for rate in [24000,48000]{
       for (rpm,t) in [(s.idle,0.),(3000.,0.4),(3000.,1.),(s.red*0.88,1.)]{
        e.init(id);
        let op=Operating{rpm,boost:t,throttle:t,..Operating::initial(s)};
        let mut peak=0f32;let mut cold=1e4f32;let mut hot=0f32;
        let dt=1./rate as f32; let span=120./rpm;let loops=(span*rate as f32*15.).round() as usize;
        let m0=e.mass();let e0=e.stored();let mut start=(0.,0.,0u64);let mut p=0.;let mut q=0.;
        for j in 0..2*loops{
          if j==loops{start=(e.work_j,e.fuel_j,e.firing.iter().sum())}
          let _=e.advance(op,dt);
          if j>=loops{
            p+=e.states[8];q+=e.states[9];
            peak=peak.max(e.states[14]);
            cold=cold.min(e.states[3]);hot=hot.max(e.states[3]);
          }
        }
        let w=(e.work_j-start.0)as f32/(loops as f32*dt);
        let f=(e.fuel_j-start.1)as f32/(loops as f32*dt);
        let balance=(e.mass()-m0-e.input_kg+e.output_kg)*1e6;
        let heat=e.stored()-e0-e.energy_in+e.energy_out-e.fuel_j+e.work_j+e.wall_j;
        println!("{id},{rpm:.1},{t},{rate},{:.2},{:.1},{:.1},{:.4},{:.4},{:.3},{:.3},{:.2},{:.6},{:.6},{},{}",peak/1e5,cold,hot,p/(loops as f32*1e5),q/(loops as f32*1e5),f/1000.,w/1000.,w/(rpm*TAU/60.),balance,heat,e.firing.iter().sum::<u64>()-start.2,e.guarded);
       }
      }
    }
}
