// node render.js OUT_DIR [seconds...]  With seconds: PNG stills. Without: demo.mp4 at 20 fps.
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path')
;(async()=>{const[out,...at]=process.argv.slice(2),b=await chromium.launch(),FPS=20,END=62
 const make=async()=>{const p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+path.join(__dirname,'index.html')+'#frames');return p}
 if(at.length){const p=await make();for(const t of at){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${out}/f${t}.png`})}}
 else{const n=FPS*END,W=4,shots=new Array(n);const pages=await Promise.all(Array.from({length:W},make));let i=0
  await Promise.all(pages.map(async p=>{while(i<n){const k=i++;await p.evaluate(t=>seek(t),k/FPS);shots[k]=await p.screenshot({type:'jpeg',quality:92})}}))
  const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',`${out}/demo.mp4`],{stdio:['pipe','inherit','inherit']})
  for(const s of shots)if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))
  f.stdin.end();await new Promise(r=>f.on('close',r))}
 await b.close()})()
