// Tone-encode NASA SVS 4851 equatorial data for the sky shader. Input is 
// north-up, centred on RA=0. EXRLoader returns data in bottom-to-top order.
import {EXRLoader} from '../build/node_modules/three/examples/jsm/loaders/EXRLoader.js'
import {FloatType} from '../build/node_modules/three/build/three.module.js'
import fs from 'node:fs'
import sharp from 'sharp'
sharp.concurrency(2)
const src='../refs/real/sky-', output='../build/env/'
const get=file=>fs.readFileSync(src+file)
const buf=get('ns8.exr')
const {data,width,height}=new EXRLoader().setDataType(FloatType).parse(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength))
const n=width*height
if(n!==8192*4096||data.length!==4*n)throw Error('Unexpected stellar grid')
const counts=new Uint32Array(1200)
let top=-1,x0=0,y0=0
for(let i=0;i<n;i++){
 let a=data[i*4+1];
 if(a>top){x0=i%width;y0=i/width|0;top=a}
 counts[Math.min(counts.length-1,Math.max(0,Math.round(Math.log10(a)*40+740)))]++
}
console.log('Brightest',top,(.5-x0/width)*360,(y0/height-.5)*180)
let sum=0,index=0
for(let p of [.005,.05,.25,.5,.85,.95,.98,.996,.999,.99988,.999998,1]){
 while(index<counts.length&&sum<n*p)sum+=counts[index++]
 console.log(p,Math.pow(10,(index-1-740)/40).toExponential(4))
}
if(process.env.PROBE)process.exit(0)

const map=Buffer.alloc(n*3)
for(let i=0;i<n;i++){
 const pixel=((height-1-Math.floor(i/width))*width+i%width)*3
 // Keep a black point between star centres. The square root encoder lets
 // tiny background stars survive 8-bit block compression.
 for(let ch=0;ch<3;ch++){
  const c=Math.min(1,Math.max(0,data[4*i+ch]))
  map[pixel+ch]=Math.round(255*Math.sqrt(c))
 }
}
const raster=sharp(map,{raw:{width,height,channels:3}})
await raster.clone().webp({quality:83,smartSubsample:true,effort:4}).toFile(output+'gaia.webp')
console.log('Celestial radiance',fs.statSync(output+'gaia.webp').size)
await raster.clone().resize(1300).linear(2.85,-2).jpeg({quality:94}).toFile('../dev/star-probe.jpg')

