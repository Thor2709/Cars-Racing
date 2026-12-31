import pathlib,sys,subprocess,concurrent.futures
def get(t):
 key,url=t
 p=pathlib.Path(key)
 if p.exists() and p.stat().st_size>256:return
 res=subprocess.run(['curl','--max-time','48','-LsS','-w','%{http_code} %{size_download}','-o',key,url],capture_output=True)
 print(key,res.stdout.decode(),res.stderr.decode()[:90],flush=True)
if __name__=='__main__':
 l=[a.strip() for a in open(sys.argv[1]) if a.strip()]
 with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,[(f'{sys.argv[2]}{i}',url) if not ' ' in url else tuple(url.split(' ',1)) for i,url in enumerate(l)]))
