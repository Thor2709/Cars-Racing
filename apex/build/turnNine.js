// Small fixtures from the operator's two Turn 9 views. All equipment sits
// behind the rail. Sign, box and cable details are visual approximations.
import {Builder,axes} from "./construct";
import {frame} from "./coords";
import {ALLOY,FRAME} from "./facades";
const grey=0x9fa7a4,white=0xe2e3dd,black=0x27292f;
export const boxes=[
 [2118.38,6.852,.88],[2175.64,6.463,1.],
 [2252.74,5.919,.73],[2322.52,9.38,.871]
];
function power(t,edge,k,index){
 const f=frame(t),d=edge+f.half;
 const b=new Builder(axes(t,d,0,f.at(d).y),'Turn 9 · supply '+index);
 // Pad with an inset cable duct. Stainless hinge and side band.
 b.box(0,.007,0,.814,.184,.686,0x777779);
 b.box(0,.121,0,.528,.185,.521,0x636b67);
 b.box(0,.196+.495*k,0,.588,.986*k,.468,white,FRAME);
 b.box(0,.196+.992*k,0,.633,.063,.507,0xf6f6ed,ALLOY);
 b.box(-.016,.181+.51*k,-.248,.519,.901*k,.027,grey,ALLOY);
 b.box(-.016,.191+.51*k,-.265,.507,.876*k,.017,white);
 for(let sign of [-1,1]){
   b.box(.222,.181+(.48+.302*sign)*k,-.276,.027,.081,.024,black);
   b.box(-.045,.688*k+.228*sign,.261,.03,.11,.019,black);
 }
 b.box(-.187,.178+.524*k,-.277,.027,.138,.035,0x373937);
 b.box(.087,.824*k,-.277,.108,.087,.013,0xe5bf39);
 for(let j=0;j<6;j++)b.box(-.3,.312+.038*j,.047,.016,.018,.226,0x777b7d);
 b.box(.024,.114,.287,.099,.248,.056,0x464946);
 for(let j=0;j<2;j++)b.beam([-.151+.19*j,.19,.269],[-.19+.162*j,-.125,.349],.037,.04,black,FRAME);
 if(index===3){
  b.box(.54,.995,0,.056,2.29,.052,grey,ALLOY);
  b.box(.528,1.896,0,.069,.51,.329,0xfdf8ed);
  b.across(.487,-.133,.133,1.815,2.034,0xf4b846);
 }
 return b;
}
export function nine(blocks,mat){
 boxes.forEach(([t,d,k],i)=>blocks.save(power(t,d,k,i),mat,297));
 // Service platform inside the basin. Axis follows the short gravel track.
 const f=frame(2150.193),edge=f.half+22.44;
 const b=new Builder(axes(2150.193,edge,-.472,f.at(edge).y),'Turn 9 · utility pad');
 b.box(.12,-.131,0,3.152,.326,2.244,0xb4ac91);
 b.box(.514,.045,.357,1.421,.079,1.143,0x77726b);
 for(let i=-1;i<=1;i++){
   b.box(1.368,.595,.777*i,.061,1.45,.06,grey,ALLOY);
   b.box(1.368,1.227,.777*i,.078,.066,.083,white);
 }
 for(let y of [.443,1.132])b.box(1.368,y,0,.052,.046,1.813,grey,ALLOY);
 b.box(-.097,.147,-.919,2.431,.229,.102,0x989180);
 blocks.save(b,mat,267);
}
