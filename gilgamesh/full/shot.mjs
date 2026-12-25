import { createRequire } from 'module';import fs from 'fs';const require=createRequire(import.meta.url);const {chromium}=require('playwright');
const [w,out,...specs]=process.argv.slice(2);
const b=await chromium.launch({executablePath:process.env.CHROME||undefined,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const p=await b.newPage();p.on('console',m=>m.text().includes('GPU stall')||console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(new URL('page.html',import.meta.url).href);
await p.evaluate(async w=>{await document.fonts.load('80px Forum','Гя');const c=document.getElementById('c');c.width=w;c.height=w*9/16;initGL(c)},+w);
let i=0;for(const s of specs){const [id,t]=s.split(':');const t0=Date.now();const d=await p.evaluate(([id,t])=>{frame(id,t);return document.getElementById('c').toDataURL('image/jpeg',.92)},[id,+t]);console.log(s,Date.now()-t0);fs.writeFileSync(`${out}_${i++}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await b.close();
