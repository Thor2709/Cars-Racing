import * as T from "three";
import {standingRoom} from "./enclosures";
import {officials} from "./posts";
import {collection} from "./construct";
import {architectural,surroundings} from "./facades";
import {supporters} from "./audience";
import {stands} from "./stands";
import {hospitality} from './hospitality';
import {wheel} from './skyline';
import {paddock} from './paddock';
import {pit} from "./pit";
import {gantries} from "./gantry";
export async function venue(scene,w,tv){
 const flags=new Float32Array(w.memory.buffer,w.signals(),18);
 const hour={value:new T.Vector4()};
 const [m,city,fans]=await Promise.all([architectural(hour,flags,tv),surroundings(scene),supporters(scene,hour)]);
 const blocks=collection(scene);
 pit(blocks,m,fans);paddock(blocks,m,fans);hospitality(blocks,m,fans);gantries(blocks,m);stands(blocks,m,fans);
 const posts=officials(blocks,m,fans);
 standingRoom(blocks,m,fans);
 const ride=wheel(scene,m);
 return (camera,point,detail,light,time,mode,count)=>{
   hour.value.set(time,light,mode==="race"&&count>0?Math.min(5,1+Math.floor((3-count)/.54)):0,mode==="race"&&count<=0?1:0);
   fans.update(camera,point,detail);
   city(camera,point,detail);
   blocks.update(camera,point,detail);posts(light);ride(camera,detail,time);
 };
}

