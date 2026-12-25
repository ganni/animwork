import { createRequire } from 'module';import fs from 'fs';const require=createRequire(import.meta.url);const {chromium}=require('playwright');
const k=+process.argv[2],N=+process.argv[3];const D={shamhat:9,ninsun:9,ishtar:9,bull:9,decree:9,statue:9,gate:9,siduri:9,flood:9,sleep:9.5,dive:9};
const all=[];for(const s in D){fs.mkdirSync('fr/'+s,{recursive:true});const n=Math.round((D[s]+.1)*60);for(let i=0;i<n;i++)all.push([s,i])}
const a=Math.floor(all.length*k/N),z=Math.floor(all.length*(k+1)/N);
const b=await chromium.launch({executablePath:process.env.CHROME||undefined,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(new URL('page.html',import.meta.url).href);
await p.evaluate(async()=>{await document.fonts.load('80px Forum','Гя');const c=document.getElementById('c');c.width=1920;c.height=1080;initGL(c)});
for(let i=a;i<z;i++){const [s,f]=all[i];const o=`fr/${s}/${String(f).padStart(4,'0')}.jpg`;if(fs.existsSync(o))continue;const d=await p.evaluate(([s,t])=>{frame(s,t);return document.getElementById('c').toDataURL('image/jpeg',.95)},[s,f/60]);fs.writeFileSync(o,Buffer.from(d.split(',')[1],'base64'))}
await b.close();console.log('done',k);
