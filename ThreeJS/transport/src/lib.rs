//! Reversible transport for the car geometry and photographs.
//! The browser decodes only assets produced with the offline encoder.
use std::io::{Cursor, Read};

#[cfg(feature = "photographs")]
use lepton_jpeg::{EnabledFeatures, SingleThreadPool};

#[cfg(feature = "photographs")]
fn config() -> EnabledFeatures {
    let mut cfg = EnabledFeatures::compat_lepton_vector_write();
    cfg.max_processor_threads = 1;
    cfg.max_jpeg_pixels = 4096 * 4096;
    cfg
}

#[cfg(all(feature = "photographs", not(target_arch = "wasm32")))]
pub fn pack_photo(src: &[u8]) -> Option<Vec<u8>> {
    let (coded, _) =
        lepton_jpeg::encode_lepton_verify(src, &config(), &SingleThreadPool {}).ok()?;
    Some(coded)
}

pub fn unpack(kind: u32, src: &[u8], dst: &mut [u8]) -> Option<()> {
    if src.is_empty() || src.len() > 48 << 20 || dst.len() > 64 << 20 {
        return None;
    }
    let len = dst.len();
    match kind {
        1 => {
            if len != src.len() {
                return None;
            }
            dst.copy_from_slice(src);
        }
        #[cfg(feature = "photographs")]
        2 => {
            let mut buf = Cursor::new(dst);
            lepton_jpeg::decode_lepton(
                &mut Cursor::new(src),
                &mut buf,
                &config(),
                &SingleThreadPool {},
            )
            .ok()?;
            if buf.position() != len as u64 {
                return None;
            }
        }
        #[cfg(feature = "geometry")]
        3 => {
            let mut reader = lzma_rust2::Lzma2Reader::new(src, 8 << 20, None);
            reader.read_exact(dst).ok()?;
            if reader.read(&mut [0u8; 1]).ok()? != 0 {
                return None;
            }
        }
        #[cfg(feature = "zstd")]
        4 => {
            let mut reader = ruzstd::decoding::StreamingDecoder::new(src).ok()?;
            reader.read_exact(dst).ok()?;
            if reader.read(&mut [0u8; 1]).ok()? != 0 {
                return None;
            }
        }
        _ => return None,
    }
    Some(())
}

#[cfg(target_arch = "wasm32")]
mod memory {
    use std::{ptr, slice};
    #[unsafe(no_mangle)]
    pub extern "C" fn reserve(n: u32) -> *mut u8 {
        if n == 0 || n > 64 << 20 {
            return ptr::null_mut();
        }
        Box::into_raw(vec![0u8; n as usize].into_boxed_slice()) as *mut u8
    }
    /// Caller returns only an unmodified allocation from reserve.
    #[unsafe(no_mangle)]
    pub unsafe extern "C" fn release(p: *mut u8, len: u32) {
        unsafe {
            drop(Box::from_raw(ptr::slice_from_raw_parts_mut(
                p,
                len as usize,
            )));
        }
    }
    /// Source and destination must be independent reserved slices.
    #[unsafe(no_mangle)]
    pub unsafe extern "C" fn decode(kind: u32, p: *const u8, n: u32, q: *mut u8, m: u32) -> i32 {
        if p.is_null() || q.is_null() {
            return 0;
        }
        let (input, output) = unsafe {
            (
                slice::from_raw_parts(p, n as usize),
                slice::from_raw_parts_mut(q, m as usize),
            )
        };
        i32::from(super::unpack(kind, input, output).is_some())
    }
}
