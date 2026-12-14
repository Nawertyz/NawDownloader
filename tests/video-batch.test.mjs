import test from 'node:test';
import assert from 'node:assert/strict';
import {videoPair} from '../src/video-batch.mjs';
import {prepareVideoDownload} from '../src/video-download.mjs';
process.env.NODE_ENV='test';
const {classify,server}=await import('../src/server.mjs');
const link=n=>'https://www.tiktok.com/@demo/video/'+n;
const pair=link(1)+'\n'+link(2);
const resolve=async url=>({ok:true,url,detectedType:'video'});
function file(n){return {mime:'video/mp4',data:Buffer.concat([Buffer.from('0000ftypisommoovmdat'),Buffer.alloc(600,n)])}}
test('two parallel calls, ordered MP4 zip',async()=>{
  let active=0,max=0;
  const {zip,saved}=await videoPair(pair,classify,async u=>{
    max=Math.max(max,++active);
    await new Promise(r=>setImmediate(r));active--;return file(+u.at(-1));
  },resolve);
  assert.equal(max,2);assert.equal(saved,2);assert.equal(zip.readUInt16LE(zip.length-12),2);
  assert.ok(zip.indexOf('Naw-1-')<zip.indexOf('Naw-2-'));
});
test('isolates exceptions, false MP4 and invalid host',async()=>{
  for(const bad of [()=>{throw Error()},()=>({mime:'video/mp4',data:Buffer.alloc(1024)})]){
    assert.equal((await videoPair(pair,classify,u=>u===link(1)?bad():file(2),resolve)).saved,1);
  }
  assert.equal((await videoPair('https://localhost/a',classify,()=>file(1),resolve)).saved,0);
  assert.equal(await videoPair(pair+'\n'+link(3),classify),null);
});
test('duplicate address, identical data and odd tail',async()=>{
  let hits=0;
  const prepare=()=>{hits++;return file(1)};
  assert.equal((await videoPair(pair,classify,prepare,async()=>resolve(link(1)))).saved,1);
  assert.equal(hits,1);
  assert.equal((await videoPair(pair,classify,prepare,resolve)).saved,1);
  assert.equal((await videoPair(link(1),classify,prepare,resolve)).saved,1);
});
test('reserve slots before resolution and release on failure',async()=>{
  let release;
  const pending=new Promise(r=>{release=r});
  const run=()=>prepareVideoDownload(link(1),'tiktok',{resolve:()=>pending});
  const first=run(),second=run();
  await assert.rejects(run(),{code:'VIDEO_BUSY'});
  release({ok:false});
  await Promise.all([first,second].map(p=>assert.rejects(p,{code:'SHORT_LINK_FAILED'})));
  await assert.rejects(run(),{code:'SHORT_LINK_FAILED'});
});
test('HTTP invalid or unavailable groups return no archive',async t=>{
  await new Promise(r=>server.listen(0,'127.0.0.1',r));t.after(()=>server.close());
  for(const [urls,status] of [['bad',200],[null,400],[pair+'\n'+link(3),400]]){
    const r=await fetch('http://127.0.0.1:'+server.address().port+'/api/download/videos',{method:'POST',body:JSON.stringify({urls})});
    assert.equal(r.status,status);assert.equal((await r.json()).ok,false);
  }
});
