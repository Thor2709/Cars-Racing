// Split surface stress test. Use the WebAssembly from the build under test.
// Both directions, both steering modes. Run after building the game.
// node tests/split-range.cjs output.json 0,1,3
const {brake,ids,bytes} = require('./split.cjs');
const fs=require('node:fs');
const {createHash}=require('node:crypto');
const out=process.argv[2];
const chosen=process.argv[3]?process.argv[3].split(',').map(Number):ids;
const lo=process.argv[4]?process.argv[4].split(',').map(Number):[.16,.225,.30,.43,.61,.82];
const speeds=process.argv[5]?process.argv[5].split(',').map(Number):[36,50,80,105,125];
const samples=[];
for(const id of chosen){
  for(const v of speeds){
    const upper=brake(id,1,1,7,v);
    for(const low of lo){
      const lower=brake(id,low,low,7,v);
      const rate=Math.max(lower.meanDecelG,.15*(4*lower.meanDecelG+upper.meanDecelG));
      for(const hand of [false,true]){
        for(const reverse of [false,true]){
          const row=brake(id,reverse?1:low,reverse?low:1,7,v,false,null,hand);
          const {stopped,headingDeg,meanDecelG,drift,maxEdgeM,splitMarginEstM,peakYaw,distance,maxSteer,earlySteer,endY,lockedWheelPct}=row;
          samples.push([id,v,low,+hand,+reverse,+stopped,meanDecelG,rate,drift,maxEdgeM,splitMarginEstM,headingDeg,peakYaw,distance,maxSteer,earlySteer,endY,lockedWheelPct]);
        }
      }
    }
  }
  console.log(id,samples.length)
}
fs.writeFileSync(out,JSON.stringify({
  sha256:createHash("sha256").update(bytes).digest('hex'),
  procedure:'All assists on. Left side reduced unless reversed. Steering initially zero, optionally a closed-loop driver after 28 ticks. Upper and lower whole-vehicle means are only proxies for adhesion. The braking-rate proxy is inspired by UN R13-H for one particular case. No compliance claim is made for any speed or surface.',
  columns:"id,kph,low,correct,reverse,stopped,meanG,rate,drift,edge,across,heading,yaw,distance,steer,firstSteer,endY,lockPct".split(','),
  samples
})+'\n');
