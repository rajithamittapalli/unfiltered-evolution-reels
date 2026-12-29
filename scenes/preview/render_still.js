// Usage: node scenes/preview/render_still.js <out.png> [clip] [t] [extra query, e.g. model=mannequin&fov=40&d=2.6]
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'../..'); const types={'.html':'text/html','.js':'text/javascript','.glb':'model/gltf-binary','.gltf':'model/gltf+json','.bin':'application/octet-stream','.png':'image/png'};
const srv=http.createServer((q,s)=>{const p=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));
 if(!p.startsWith(ROOT)||!fs.existsSync(p)){s.writeHead(404);return s.end();}
 s.writeHead(200,{'Content-Type':types[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(s);});
(async()=>{await new Promise(a=>srv.listen(0,'127.0.0.1',a)); const port=srv.address().port,[out,clip='Idle_Tired_Loop',t='0.6',extra='']=process.argv.slice(2);
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 pg.on('pageerror',e=>console.error('page error:',e.message));
 await pg.goto(`http://127.0.0.1:${port}/scenes/preview/index.html?clip=${clip}&t=${t}&${extra}`);
 await pg.waitForFunction(()=>window.__done,null,{timeout:120000});
 console.log(JSON.stringify(await pg.evaluate(()=>window.__info)));
 await pg.locator('canvas').screenshot({path:out}); await b.close(); srv.close();})().catch(e=>{console.error(e);process.exit(1);});
