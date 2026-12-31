// Local contact sheets for the two fixed observation cameras. The photographs
// are loaded from the source library only when the reviewer has them locally.
const sharp=require('sharp')
const {resolve}=require('node:path')
const fs=require('node:fs')
sharp.cache(false)
sharp.concurrency(1)
const root=resolve(__dirname,'..'), json=k=>JSON.parse(fs.readFileSync(resolve(root,'road',k)))
const cases=json('oblique.json'),lenses=json('oblique-lenses.json')
const bounds=[
 [[30,141,428,364],[0,139,337,385]],
 [[27,123,574,391],[393,93,785,356]],
 [[42,181,528,451],[504,340,800,491]],
 [[274,203,782,456],[422,199,748,391]],
 [[78,220,440,437],[12,169,473,511]],
 [[467,279,741,426],[393,182,587,323]],
 [[439,124,797,324],[0,77,423,391]]
]
async function board(stage,slot,file,width=540) {
 const rows=[],source=[json('matches/'+slot+'.json'),lenses[slot-8]], id=slot-8
 let top=0
 for(const [j,camera] of source.entries()){
  const [left,up,right,down]=bounds[id][j]
  const x0=camera.photo[1],y0=camera.photo[2],k=camera.photo[0]
  const photo=resolve(root,'refs/real',j?cases[id].ref:camera.ref)
  const draw=resolve(root,'dev/road05',stage,String(slot),j?'Oblique.jpg':'Photo.jpg')
  const height=Math.round(width*(down-up)/(right-left))
  for(const [col,path] of [photo,draw].entries()){
   const src=sharp(path), {width:w,height:h}=await src.metadata()
   const scale=col?w*k/500:w/800
   const x=col?x0*w/500:0, y=col?y0*w/500:0
   const xn=Math.round(x+left*scale),yn=Math.round(y+up*scale)
   const W=Math.round(scale*(right-left)),H=Math.round(scale*(down-up))
   const input=await src.extract({left:Math.max(0,xn),top:Math.max(0,yn),width:Math.min(xn+W,w)-Math.max(0,xn),height:Math.min(yn+H,h)-Math.max(0,yn)}).png().toBuffer()
   const pad={left:Math.max(0,-xn),top:Math.max(0,-yn),right:Math.max(0,xn+W-w),bottom:Math.max(0,yn+H-h),background:'#17191e'}
   const full=await sharp(input).extend(pad).png().toBuffer()
   rows.push({input:await sharp(full).resize(width,height,{fit:'fill'}).png().toBuffer(),top,left:col*(width+4)})
  }
  top+=height+5
 }
 await sharp({create:{width:width*2+4,height:top,channels:3,background:'#17191e'}}).composite(rows).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(file)
}
if(require.main===module)board(process.argv[2],Number(process.argv[3]),process.argv[4],parseInt(process.argv[5])||550)

