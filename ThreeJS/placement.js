// Keep the renderer and the offline ray tracer on exactly the same geometry.
import {standingRoom} from "./enclosures";
import {nine} from "./turnNine";
import {ridge} from "./ridge";
import {infield} from "./infield";
import {officials} from "./posts";
import {stands} from "./stands";
import {hospitality} from "./hospitality";
import {paddock} from "./paddock";
import {pit} from "./pit";
import {gantries} from "./gantry";
export function place(blocks,m,fans){
 pit(blocks,m,fans);
 paddock(blocks,m,fans);
 hospitality(blocks,m,fans);
 gantries(blocks,m);
 stands(blocks,m,fans);
 infield(blocks,m,fans);
 ridge(blocks,m,fans);
 nine(blocks,m);
 const posts=officials(blocks,m,fans);
 standingRoom(blocks,m,fans);
 return posts;
}
