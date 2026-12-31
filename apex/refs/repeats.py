"""Screen related photos for repeated crops, identical bytes, and shared framing.
Pass roster indices after the filename. Requires PHOTO_REVIEW/photos.
This is a shortlist for review, never authority to discard a photo or clear rights.
"""
import argparse,os,json,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import itertools
import cv2,numpy as np
cv2.setNumThreads(1)
root=Path(__file__).resolve().parents[1]
def features(q):
 path=Path(os.environ['PHOTO_REVIEW'])/'photos'/q['photo']
 if not path.is_file():return None
 if hashlib.sha256(path.read_bytes()).hexdigest()!=q['sha256']:raise ValueError(path)
 img=cv2.imread(str(path),cv2.IMREAD_REDUCED_GRAYSCALE_2 if min(q['width'],q['height'])>800 else cv2.IMREAD_GRAYSCALE)
 img=cv2.resize(img,(512,296),interpolation=cv2.INTER_AREA)
 kp,des=cv2.SIFT_create(nfeatures=440).detectAndCompute(img,None)
 if des is None:des=np.zeros((0,128),np.float32)
 ids=sorted(range(len(kp)),key=lambda i:-kp[i].response)
 return np.array([kp[i].pt for i in ids],np.float32),des[ids],img
def pair(ab):
 a,b=ab
 if a['sha256']==b['sha256']:return dict(a=a['photo'],b=b['photo'],status='identical bytes')
 def ratio(x,y):
  return [m for m,n in cv2.BFMatcher().knnMatch(x,y,k=2)if m.distance<.72*n.distance]
 p,x,ref=bank[a['photo']]
 q,y,target=bank[b['photo']]
 if min(len(x),len(y))<14:return
 if len(ratio(x[:84],y[:84]))<5:return
 z=ratio(x,y)
 if len(z)<14:return
 src=np.array([p[m.queryIdx]for m in z]);dst=np.array([q[m.trainIdx]for m in z])
 h,s=cv2.findHomography(src,dst,cv2.RANSAC,2.5)
 if h is None:return
 n=int(s.sum())
 if n<14 or n<.55*len(z):return
 def area(points):
  return cv2.contourArea(cv2.convexHull(points[s.reshape(-1)>0]))/ref.size
 spread=max(area(src),area(dst))
 if spread<.08:return
 mask=cv2.warpPerspective(np.full_like(ref,255),h,(512,296))>252
 if mask.mean()<.12:return
 projected=cv2.warpPerspective(ref,h,(512,296))
 r=float(np.corrcoef(projected[mask],target[mask])[0,1])
 if not np.isfinite(r)or r<.72:return
 return dict(a=a['photo'],b=b['photo'],status='likely repeat'if r>=.95 and n>=22 else 'similar projection, verify',matches=len(z),inliers=n,coverage=round(spread,3),overlap=round(float(mask.mean()),3),luminanceCorrelation=round(r,4))
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('slots',nargs='+',type=int)
 parser.add_argument('--out',default='dev/technical/overlap.json')
 opt=parser.parse_args()
 lib=json.loads((root/'docs'/'ReferenceLibrary.json').read_text())
 groups={i:[r for r in lib['photos'] if i in r.get('slots',[])or r['subject']==lib['roster'][i]]for i in opt.slots}
 union={r['photo']:r for group in groups.values()for r in group}
 with ThreadPoolExecutor(3)as pool:
  bank.update(zip(union,pool.map(features,union.values())))
  missing=[k for k,v in bank.items()if v is None]
  pairs={tuple(sorted([a['photo'],b['photo']])):(a,b) for items in groups.values()for a,b in itertools.combinations(items,2)if bank[a['photo']] is not None and bank[b['photo']] is not None}
  print(len(bank),'candidates',len(missing),'missing',len(pairs),'pairs',flush=True)
  results=[]
  # Bound memory when screening tens of thousands of pairs.
  it=iter(pairs.values())
  while chunk:=list(itertools.islice(it,800)):
   results.extend(m for m in pool.map(pair,chunk)if m)
 report=dict(scope='Repeat screening within subjects in the fresh reference library. Similar cameras, shared backgrounds or lighting changes can trigger a match. Less overlap, a changed aspect ratio or a flat panel can evade detection. No photographs are deleted.',method='SHA-256, then SIFT descriptor ratio below 0.72, RANSAC with 2.5 px threshold at 512 by 296. A likely repeat also needs 22 aligned marks and 0.95 luminance correlation after registration. Review each pair before relying on it.',subjects=[lib['roster'][i]for i in opt.slots],photos=len(bank),missing=missing,comparedPairs=len(pairs),candidates=results)
 (root/opt.out).write_text(json.dumps(report,indent=1)+'\n')
 print(len(results),'candidates for visual check.')
bank={}
if __name__=='__main__':main()
