import test from 'node:test';
import assert from 'node:assert/strict';
import {handle,compactInspection} from '../cloudflare/worker.mjs';
const request=(path,body)=>new Request('https://edge.example'+path,body===undefined?{}:{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)});
const noNetwork=()=>{throw new Error('unexpected upstream call')};
test('edge health independent of origin',async()=>{
 const r=await handle(request('/health'),noNetwork);assert.equal(r.status,200);assert.equal((await r.json()).originStatus,'not_checked');
});
test('reject unlisted proxy routes',async()=>{
 const r=await handle(request('/https://example.org'),noNetwork);assert.equal(r.status,404);
});
test('reject GET on POST routes',async()=>{
 const r=await handle(request('/api/inspect'),noNetwork);assert.equal(r.status,405);
});
test('reject invalid JSON body',async()=>{
 const r=await handle(request('/api/inspect',{}),noNetwork);assert.equal(r.status,400);
});
test('reject oversized requests',async()=>{
 const r=await handle(request('/api/inspect',{url:'x'.repeat(9000)}),noNetwork);assert.equal(r.status,413);
});
test('compact inspection preserves boolean, type, index and snapshot',async()=>{
 const source={ok:true,platform:'douyin',detectedType:'image',snapshotId:'abc',items:[{index:1,id:'1',kind:'image',title:'Ảnh 1',thumbnail:'https://example.org/preview',downloadable:true,originalUrl:'https://example.org/original'}]};
 const r=await handle(request('/api/shortcut/inspect',{url:'https://v.douyin.com/abc/'}),async(url,options)=>{
 assert.equal(url,'https://naw-downloader-api.onrender.com/api/inspect');assert.equal(options.redirect,'manual');assert.equal(JSON.parse(options.body).url,'https://v.douyin.com/abc/');return Response.json(source);
 });
 const v=await r.json();assert.equal(v.ok,true);assert.equal(v.detectedType,'image');assert.equal(v.items[0].index,1);assert.equal(v.snapshotId,'abc');assert.equal(v.mediaCount,1);assert.equal(v.items[0].downloadable,true);assert.equal(v.items[0].originalUrl,undefined);
});
test('compact inspection does not turn upstream error into success',async()=>{
 const r=await handle(request('/api/shortcut/inspect',{url:'https://example.org'}),async()=>Response.json({ok:false,error:'UNSUPPORTED_PLATFORM'},{status:400}));
 assert.equal(r.status,400);assert.equal((await r.json()).ok,false);
});
test('binary response is streamed unchanged',async()=>{
 const bytes=new Uint8Array([0,1,2,255]);
 const r=await handle(request('/api/download/image',{url:'https://v.douyin.com/a/',index:2,snapshotId:'abc'}),async(url,opts)=>{
 assert.equal(url,'https://naw-downloader-api.onrender.com/api/download/image');assert.equal(JSON.parse(opts.body).index,2);
 return new Response(bytes,{headers:{'content-type':'image/png','content-disposition':'attachment; filename="photo.png"'}});
 });
 assert.equal(r.headers.get('content-type'),'image/png');assert.deepEqual(new Uint8Array(await r.arrayBuffer()),bytes);
});
test('reject upstream redirects',async()=>{
 const r=await handle(request('/api/inspect',{url:'https://example.org'}),async()=>new Response(null,{status:302,headers:{location:'https://example.org'}}));assert.equal(r.status,502);
});
test('upstream failure returns safe JSON',async()=>{
 const r=await handle(request('/api/inspect',{url:'https://example.org'}),noNetwork);assert.equal(r.status,502);assert.equal((await r.json()).error,'ORIGIN_UNAVAILABLE');
});
test('no arbitrary forward headers or origin query',async()=>{
 await handle(new Request('https://edge.example/api/capabilities?origin=https://example.org',{headers:{authorization:'secret',cookie:'secret'}}),async(url,opts)=>{
 assert.equal(url,'https://naw-downloader-api.onrender.com/api/capabilities');assert.equal(opts.headers.authorization,undefined);assert.equal(opts.headers.cookie,undefined);return Response.json({ok:true});
 });
});
test('origin health checks actual backend',async()=>{
 const r=await handle(request('/health/origin'),async(url)=>{assert.equal(url,'https://naw-downloader-api.onrender.com/health');return Response.json({ok:true})});assert.equal((await r.json()).ok,true);
});
