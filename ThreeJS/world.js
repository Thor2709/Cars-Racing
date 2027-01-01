import {horizonShade,receive} from './shelter';
import {outerPhoto,coast} from './coast';
import {foliage} from "./plants";
import {venue} from "./venue";
import {barriers} from "./barrier";
import {ground} from "./ground";
import {roadMesh} from "./roads";
export * from "./coords";
export async function world(scene,w,tv){
 const ortho=outerPhoto(),binder=roadMesh(scene,w);
 const [,rails,town,plants,coastal,shelter]=await Promise.all([ground(scene,binder,ortho),barriers(scene,w),venue(scene,w,tv),foliage(scene),ortho.then(t=>coast(scene,t)),horizonShade()]);
 const occupancy=receive(scene,shelter);
 return (camera,point,detail,light,time,mode,count)=>{occupancy(light,detail);rails(camera,point,detail);town(camera,point,detail,light,time,mode,count);plants(camera,point,detail,light,time);coastal(camera,detail,light,time);};
}

