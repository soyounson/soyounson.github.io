const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
  const mode=process.argv[2]||'stills';
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto('file://'+__dirname+'/scene.html');if(process.env.SUBS)await p.evaluate(()=>window.SHOW_SUBS=true);
  await p.evaluate(async()=>{await document.fonts.load('700 40px Inter');await document.fonts.load('400 40px Inter');await document.fonts.load('800 40px Inter');await document.fonts.load('900 40px Inter');await document.fonts.load('600 40px Inter');await document.fonts.ready});
  if(mode==='stills'){
    const ts=(process.argv[3]||'1').split(',').map(Number);fs.mkdirSync('stills',{recursive:true});
    for(const t of ts){const d=await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',0.85)},t);
      fs.writeFileSync(`stills/t${t.toFixed(2)}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
  }else{
    const fps=30;const total=await p.evaluate(()=>TOTAL);const n=Math.round(total*fps);
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',process.argv[3]||'out.mp4'],{stdio:['pipe','inherit','inherit']});
    for(let i=0;i<n;i++){const d=await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',0.95)},i/fps);
      const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%150===0)console.log('frame',i,'/',n)}
    ff.stdin.end();await new Promise(r=>ff.on('close',r));
  }
  console.log('errors:',JSON.stringify(errs));await b.close();
})();
