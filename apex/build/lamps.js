// The values here are in renderer units. Switching geometry is shared by
// the models, road shader and inspection screen. No intensity is in lux.
export const modes=["Automatic","Off","Low beam","High beam"];
export const indicator=["Auto lights","Lights off","Low beam","High beam"];
export function headlight(id,switchAt,dark){
 if(switchAt>=0)return +(switchAt>0);
 // Dedicated daytime running lamps have their own circuit on the G11 and
 // current Vantage. Never lift the 944's pods just to illuminate the sidelight.
 if(id>=8)return +(dark>.08);
 return Math.min(1,.255+dark*1.4);
}
export function roadLights(id,switchAt,dark,dip,brake,reverse,fog,apply){
 const full=switchAt===2?dip:0;
 const drl=switchAt===0?0:(dip>0?.48:1);
 const marker=dip*(.35+.63*dark);
 const lit=brake>.013;
 // Never tie a stop filament to the headlight switch or modulate its
 // voltage with ABS pressure. Brake and reverse can be active together.
 const stop=lit?7.45+2.68*dark:0;
 const rear=dip*(.52+.714*dark);
 const combined=rear+stop;
 apply("Headlamps",dip*(3.86+2.4*dark)+(id===9||id===10?full*3.93:0));
 apply("Full beam",full*(5.02+3.39*dark));
 apply("Position",marker*1.65);
 apply("Daylight",drl*3.47);
 apply("Fog lamp",fog&&!full?3.12*dip:0);
 apply("Rear guides",rear*2.11);
 apply("Brake",stop);
 apply("Dual",combined);
 apply("Reverse",reverse?3.72+1.64*dark:0);
 apply("Plate lamp",marker*1.156);
 apply("Tail and brake",id===10?combined:id===8||id===11?rear:id===13?rear*2.42:0);
}
