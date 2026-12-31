#[cfg(not(target_arch = "wasm32"))]
fn main() {
    use std::{env, fs};
    let args: Vec<_> = env::args().collect();
    let src = fs::read(&args[2]).unwrap();
    let cmd = &args[1][..];
    let output = match cmd {
        #[cfg(feature = "photographs")]
        "photo" => trackpack::pack_photo(&src).unwrap_or_default(),
        "verify" => {
            let mut dst = vec![0u8; args[4].parse().unwrap()];
            trackpack::unpack(args[5].parse().unwrap(), &src, &mut dst).expect("Failed to decode");
            dst
        }
        _ => panic!("Unknown job"),
    };
    println!("{} {} {}", args[2], src.len(), output.len());
    fs::write(&args[3], output).unwrap()
}
#[cfg(target_arch = "wasm32")]
fn main() {}
