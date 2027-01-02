// Optional browser check for verified archive photos. This works on the
// local image without network requests or modifying the saved hand marks.
// Samples along an old straight chord are never counted as observations.
function nativeField(image,grid){
 const [gw,gh]=grid
 const width=image.width,height=image.height
 const sx=width/gw,sy=height/gh
 if(width*height>50000000 || Math.abs(sx/sy-1)>.009)
   throw Error('The photo and study have different framing. Check this shot by eye.')
 const canvas=document.createElement('canvas')
 canvas.width=width;canvas.height=height
 const ctx=canvas.getContext('2d',{willReadFrequently:true})
 ctx.drawImage(image,0,0)
 const pixels=ctx.getImageData(0,0,width,height).data
 // Bilinear samples are located at pixel centres.
 function sampleAt(x,y,channel){
  x=x*sx-.5;y=y*sy-.5
  const u=Math.floor(x),v=Math.floor(y)
  if(u<0||v<0||u+1>=width||v+1>=height)return NaN
  const a=(v*width+u)*4+channel,b=a+4*width
  return (pixels[a]*(1-x+u)+pixels[a+4]*(x-u))*(1-y+v)+
         (pixels[b]*(1-x+u)+pixels[b+4]*(x-u))*(y-v)
 }
 return {sampleAt,sx,sy,gw,gh}
}

function traceLocal(field,boundaries){
 const {sampleAt,sx,sy,gw}=field
 const unit=Math.max(.65,gw/1000)
 const rad=4.6*unit,step=.38*unit,reach=.78*unit
 const round=x=>Math.round(x*1000)/1000
 const deltas=Math.ceil(rad/step)
 function measure(line,loop,i){
  const p=line[i],a=line[i-1]||(loop?line.at(-1):p),b=line[i+1]||(loop?line[0]:p)
  const dx=b[0]-a[0],dy=b[1]-a[1],r=Math.hypot(dx,dy)
  if(r<.03)return [{cost:1,d:0,p,hit:false}]
  const tx=dx/r,ty=dy/r,nx=-ty,ny=tx
  const scores=[]
  for(let k=-deltas;k<=deltas;k++){
   let sum=0
   for(let channel=0;channel<3;channel++){
    let change=0
    for(const j of [-1,0,1]){
     const x=p[0]+nx*k*step+tx*j*reach,y=p[1]+ny*k*step+ty*j*reach
     change+=(j===0?.5:.25)*(sampleAt(x+nx*reach,y+ny*reach,channel)-sampleAt(x-nx*reach,y-ny*reach,channel))
    }
    sum+=change*change
   }
   scores.push(Number.isFinite(sum)?Math.sqrt(sum/3):0)
  }
  const candidates=[]
  for(let k=1;k<scores.length-1;k++){
   const a=scores[k-1],v=scores[k],b=scores[k+1]
   if(v<10||v<a||v<=b)continue
   const f=Math.max(-.5,Math.min(.5,.5*(a-b)/(a+b-2*v)))
   const d=(k-deltas+f)*step
   const q=[round(p[0]+nx*d),round(p[1]+ny*d)]
   candidates.push({d,p:q,cost:Math.log1p(30/v)*.54+.58*(d/rad)**2,hit:true})
  }
  candidates.sort((a,b)=>a.cost-b.cost)
  // No visible edge is a valid state. Do not bridge gaps in evidence.
  return [...candidates.slice(0,3),{cost:.82,p,d:0,hit:false}]
 }
 function jump(a,b){
  if(!a.hit||!b.hit)return a.hit===b.hit?0:.12
  return .17*(Math.hypot(1,(a.d-b.d)/unit)-1)
 }
 function chain(c,loop){
  let bestCost=Infinity,best
  for(let start=0;start<(loop?c[0].length:1);start++){
   let costs=c[0].map((s,k)=>!loop||k===start?s.cost:Infinity)
   const previous=[]
   for(let i=1;i<c.length;i++){
    const links=[]
    const next=c[i].map(a=>{
     let low=Infinity,index=-1
     costs.forEach((v,k)=>{
      const value=v+jump(c[i-1][k],a)
      if(value<low){low=value;index=k}
     })
     links.push(index)
     return low+a.cost
    })
    costs=next;previous.push(links)
   }
   costs.forEach((value,k)=>{
    const v=value+(loop?jump(c.at(-1)[k],c[0][start]):0)
    if(v>=bestCost)return
    bestCost=v
    let sel=k
    best=Array(c.length)
    for(let j=c.length-1;j>=0;j--){
      best[j]=c[j][sel]
      if(j)sel=previous[j-1][sel]
    }
   })
  }
  return best
 }
 return boundaries.map(([name,line,marks,loop])=>{
  const candidates=line.map((_,i)=>measure(line,loop,i))
  const chosen=chain(candidates,loop)
  return {name,loop,marks,xy:chosen.map(a=>a.p),hit:chosen.map(a=>a.hit)}
 })
}

function overlayPoints(ctx,grid,curves,s,dots){
 ctx.lineWidth=1.9/s;ctx.lineCap='round'
 for(const {xy,hit,loop} of curves){
  for(let i=1;i<xy.length+Number(loop);i++){
   const j=i%xy.length
   ctx.beginPath();ctx.moveTo(...xy[i-1]);ctx.lineTo(...xy[j])
   ctx.strokeStyle=hit[i-1]&&hit[j]?'#89f5cf':'#c68a55'
   ctx.setLineDash(hit[i-1]&&hit[j]?[]:[4/s,3/s])
   ctx.stroke()
  }
  ctx.setLineDash([])
  if(dots)xy.forEach(([x,y],j)=>{
    ctx.beginPath();ctx.arc(x,y,2.6/s,0,Math.PI*2)
    ctx.lineWidth=.85/s;ctx.fillStyle=hit[j]?'#8cffcd':'#12202b'
    ctx.strokeStyle=hit[j]?'#17222d':'#ffaf60';ctx.fill();ctx.stroke()
  })
 }
}
