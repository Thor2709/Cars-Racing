const sharp=require('sharp');
sharp.concurrency(1);sharp.cache(false);
const {basename}=require('path');
(async()=>{
 const [out,dim,cols,...files]=process.argv.slice(2),width=+dim,height=Math.round(width*.615),pitch=height+23;
 const images=[];let i=0;
 for(const file of files){
   let input;
   try{input=await sharp(file).resize(width-3,height,{fit:'contain',background:'#111212'}).jpeg().toBuffer();}
   catch(e){console.log('skip',file);continue;}
   let left=width*(i%cols),top=pitch*Math.floor(i/cols);
   images.push({input,left,top});
   images.push({input:Buffer.from('<svg width="'+width+'" height="21"><text x="8" y="15" fill="#ecebde" style="font:13px DejaVu Sans">'+basename(file).split('.jpg')[0].slice(0,36)+'</text></svg>'),left,top:top+height});i++;
 }
 await sharp({create:{width:+cols*width,height:pitch*Math.ceil(i/cols),channels:3,background:'#191a1b'}}).composite(images).jpeg({quality:86}).toFile(out);
})();
