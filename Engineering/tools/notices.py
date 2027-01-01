"""Refresh notices for the transport WebAssembly file from Cargo package metadata."""
from pathlib import Path
import os,subprocess,tomllib
root=Path(__file__).resolve().parents[1]
folder=root/'build/transport'
packages=set(subprocess.check_output(['cargo','tree','--locked','--offline','--prefix','none','--target','wasm32-unknown-unknown','--no-dedupe'],cwd=folder,text=True).splitlines())
registry=Path(os.environ.get('CARGO_HOME',Path.home()/'.cargo'))/'registry/src'
license_files={}
groups=[];apache=[]
for item in sorted(packages):
 if item.startswith('trackpack'):continue
 k,v=item.split(' ')[:2];ver=v[1:]
 p=next(registry.glob('*/'+k+'-'+ver))
 meta=tomllib.loads((p/'Cargo.toml').read_text())['package']
 lic=meta['license']
 groups.append(f"{k} {ver} · {lic}\nhttps://crates.io/crates/{k}/{ver}")
 def add(name):
  data=(p/name).read_text().strip();license_files.setdefault(data,[]).append(k)
 if "Apache-2.0" in lic:apache.append(k)
 if "Unicode-3.0" in lic:add('LICENSE-UNICODE')
 if k in ('git-version','git-version-macro','byteorder'):add('COPYING' if k!='byteorder' else 'LICENSE-MIT')
 elif k=='default-boxed':add('LICENSE')
 elif k=='simd-adler32':add('LICENSE.md')
 elif k=='default-boxed-derive':pass
 elif 'Apache-2.0' not in lic:raise ValueError(k)
license_files[next(registry.glob('*/lzma-rust2-*/LICENSE')).read_text().strip()]=apache
for key,items in license_files.items():
 if 'default-boxed' in items:items.append('default-boxed-derive')
text=['Rust transport decoder','Lepton JPEG compression by Microsoft Corporation, based on work by Dropbox.\nThe source manifest, versions and WebAssembly bindings accompany the project.','Third-party packages',*groups]
for k,values in license_files.items():text+=[' · '.join(sorted(set(values))),k]
(root/'build/Transport-LICENSE').write_text('\n\n'.join(text)+'\n')
