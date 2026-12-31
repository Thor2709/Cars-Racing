// Bake the rotation once. The phone/desktop runtime needs neither a location
// permission nor a network connection. The sky is fixed to a real winter evening.
const A = require('astronomy-engine'),fs=require('fs'),assert=require('assert/strict')
const T=require('../build/node_modules/three'),V=T.Vector3
const env='../build/env/',inp='../refs/real/'
const site={latitude:52.38885,longitude:4.5408,elevation:13,utc:'2026-12-18T22:00:00.000Z'}
const date=new Date(site.utc),loc=new A.Observer(site.latitude,site.longitude,site.elevation)
const deg=Math.PI/180, round=x=>Math.round(x*1e8)/1e8
const toArr=p=>p.toArray().map(round)
const orient=A.Rotation_EQJ_HOR(date,loc)
const earthToHorizon=vector=>{
 const h=A.RotateVector(orient,vector)
 // RD New grid north is slightly west of true north at Zandvoort.
 // pyproj's meridian convergence = -0.6698 degrees at the paddock.
 const c=-.66979625*deg
 return new V(-h.y,h.z,-h.x).applyAxisAngle(new V(0,1,0),c)
}
const base=[0,1,2].map(i=>earthToHorizon(new A.Vector(+(i===0),+(i===1),+(i===2),date)))
assert(Math.abs(new V().crossVectors(base[0],base[1]).dot(base[2])-1)<.000001)
const coord=(ra,dec)=>{
 let r=ra*deg,d=dec*deg
 return new V().addScaledVector(base[0],Math.cos(d)*Math.cos(r))
  .addScaledVector(base[1],Math.cos(d)*Math.sin(r)).addScaledVector(base[2],Math.sin(d))
}
function find(planet){
 const p=A.Equator(planet,date,loc,false,true)
 const world=earthToHorizon(p.vec).normalize()
 const other=A.Equator(planet,date,loc,true,true),h=A.Horizon(date,loc,other.ra,other.dec)
 let discrepancy=Math.abs(Math.asin(world.y)/deg-h.altitude)
 assert(discrepancy<.00005)
 return {az:round(h.azimuth),alt:round(h.altitude),distanceKm:p.dist*A.KM_PER_AU,world}
}
const moon=find('Moon'),sun=find('Sun'),axis=A.RotationAxis('Moon',date)
const pole=earthToHorizon(axis.north).normalize()
const centre=moon.world.clone().negate()
// Use the IAU lunar prime meridian, not a permanently face-on globe.
const k=new V().crossVectors(base[2],pole).normalize()
const meridian=k.clone().applyAxisAngle(pole,axis.spin*deg)
const right=new V().crossVectors(pole,meridian)
const fraction=A.Illumination('Moon',date).phase_fraction
const dia=2*Math.asin(1737.4/moon.distanceKm)
const lunar={az:moon.az,alt:moon.alt,km:round(moon.distanceKm),direction:toArr(moon.world),size:dia,lit:round(fraction),pole:toArr(pole),meridian:toArr(meridian),east:toArr(right),sun:toArr(sun.world)}
assert(meridian.dot(centre)>.97)
console.log('Site',site,'Moon',moon.az,moon.alt,dia/deg,fraction,'libration',Math.asin(right.dot(centre))/deg,Math.asin(pole.dot(centre))/deg)
// Angular dimensions are for the depicted field. The minor extent follows the JPEG.
const deep=[
 ['M31','Andromeda Galaxy',10.68471,41.26875,3.5,0,2.73,1.23,'NASA/JPL/California Institute of Technology'],
 ['M42','Orion Nebula',83.82208,-5.39111,.525,0,.47,1.28,'NASA, ESA, M. Robberto and the Hubble Space Telescope Orion Treasury Project Team'],
 ['M33','Triangulum Galaxy',23.46208,30.66019,.415,0,.43,1.08,'NASA, ESA, M. Durbin, J. Dalcanton and B. Williams'],
 ['M1','Crab Nebula',83.63308,22.01450,.129,0,.14,1.18,'NASA, ESA, J. Hester and A. Loll']
].map(([id,label,ra,dec,width,pa,field,gain,credit])=>{
 const p=coord(ra,dec),north=base[2].clone().addScaledVector(p,-p.dot(base[2])).normalize()
 const left=new V().crossVectors(north,p).normalize()
 const east=left.clone().multiplyScalar(Math.sin(pa*deg)).addScaledVector(north,Math.cos(pa*deg))
 const ux=pa?east.negate():left.clone().negate()
 const uy=new V().crossVectors(ux,p).normalize()
 // Patch v-up is the top of the Hubble field. East is on the observer's left.
 const alt=Math.asin(p.y)/deg
 console.log(id,alt.toFixed(3),toArr(ux))
 assert(alt>0)
 return {id,label,ra,dec,direction:toArr(p),x:toArr(ux),y:toArr(uy),width,field,gain,credit}
})
// HIP catalogue to 6th magnitude, D3 Celestial. Colour is a bounded Planck
// approximation driven by catalogue B-V. Retain the brightest planets separately.
let pts=[],hip=JSON.parse(fs.readFileSync(inp+'sky-cel')).features
const stars=[]
function add(p,mag,bv){
 if(p.y<.005)return
 const clip=x=>Math.min(1,Math.max(0,x)),ci=Number.isFinite(+bv)?+bv:.6
 let warm=clip((ci+.06)/1.3),blue=1-clip((ci+.4)/.66)
 let color=[1-.46*blue,1-.19*warm-.218*blue,1-.694*warm]
 let luminance=Math.pow(10,(-.278)*(mag-2.45))
 // Store exact direction as f32. No angular rounding that would cause parallax under zoom.
 pts.push(...p.toArray(),...color,luminance,mag)
}
for(let s of hip){
 const co=s.geometry.coordinates,m=s.properties.mag
 const p=coord(...co)
 add(p,m,s.properties.bv)
 if(m<1.6&&p.y>.03)stars.push([s.id,m,toArr(p)])
}
const planets=[]
for(let name of ['Mercury','Venus','Mars','Jupiter','Saturn','Uranus']){
 const planet=find(name),m=A.Illumination(name,date).mag
 if(planet.alt<0)continue
 planets.push({name,mag:round(m),direction:toArr(planet.world)})
 add(planet.world,m,name==='Mars'?1.36:.66)
}
const sky={site,basis:base.map(toArr),moon:lunar,stars:pts.length/8,planets,deep}
assert(sky.stars>2100&&sky.moon.alt>20&&Math.abs(.5*(1+centre.dot(sun.world))-fraction)<.02)
console.log(sky.stars,'points, visible planets',planets.map(x=>x.name).join(', '),'zenith check',stars.length)
fs.writeFileSync(env+'ephemeris.json',JSON.stringify(sky))
fs.writeFileSync(env+'hip.bin',Buffer.from(new Float32Array(pts).buffer))

