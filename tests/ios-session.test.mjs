import test from 'node:test';
import assert from 'node:assert/strict';
import {saveInspection} from '../src/inspection-snapshots.mjs';
process.env.NODE_ENV='test';
const {server}=await import('../src/server.mjs');
const url='https://www.tiktok.com/@sample/photo/123';
const items=Array.from({length:34},(_,i)=>({
  index:i+1,kind:'image',downloadable:true,originalSourceKind:'imagePost.imageURL',
  originalUrl:'https://p16.tiktokcdn.com/'+(i+1)
}));
const snapshotId=saveInspection(url,'tiktok',{ok:true,items});
const http=global.fetch;
test.before(()=>new Promise(resolve=>server.listen(0,'127.0.0.1',resolve)));
test.after(()=>server.close());
test.afterEach(()=>{global.fetch=http});
function post(fields){
  return http('http://127.0.0.1:'+server.address().port+'/api/download/'+('indices' in fields?'images':'image'),
    {method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url,snapshotId,...fields})});
}
for (const selected of [[9],[32,2,18,6],items.slice(0,15).map(x=>x.index),items.map(x=>x.index)]) {
  test('HTTP, mocked CDN, preserve '+selected.length+' selected indices',async()=>{
    const seen=[];
    global.fetch=async link=>{
      const index=Number(new URL(link).pathname.slice(1));
      seen.push(index);
      return new Response(Uint8Array.of(255,216,255,index,255,217),{headers:{'content-type':'image/jpeg'}});
    };
    for(let i=0;i<selected.length;i+=3){
      const indices=selected.slice(i,i+3);
      const r=await post(indices.length===1?{index:indices[0]}:{indices});
      assert.equal(r.status,200);
      const b=Buffer.from(await r.arrayBuffer());
      if(indices.length===1)assert.equal(b[3],indices[0]);
      else {
        assert.equal(b.readUInt16LE(b.length-12),indices.length);
        for(const n of indices)assert.ok(b.includes('NawDownloader-'+String(n).padStart(2,'0')+'.jpg'));
      }
    }
    assert.deepEqual(seen,selected);
  });
}
test('invalid snapshot, URL mismatch and duplicate indices',async()=>{
  assert.equal((await post({index:1,snapshotId:'expired'})).status,409);
  assert.equal((await post({index:1,url:url+'4'})).status,409);
  assert.equal((await (await post({indices:[1,1]})).json()).error,'PHOTO_SELECTION_INVALID');
});
test('reject JSON masquerading as JPEG',async()=>{
  global.fetch=async()=>new Response('{"ok":false}',{headers:{'content-type':'image/jpeg'}});
  assert.equal((await (await post({index:1})).json()).error,'PHOTO_SIGNATURE_INVALID');
});
for(const name of ['TimeoutError','TypeError']){
  test('map upstream '+name+' and release busy lock',async()=>{
    global.fetch=async()=>{throw Object.assign(new Error('fetch failed'),{name})};
    const r=await post({index:1});
    assert.equal(r.status,name==='TimeoutError'?504:502);
    assert.equal((await r.json()).error,name==='TimeoutError'?'PHOTO_TIMEOUT':'PHOTO_NETWORK');
  });
}
test('video/audio reject stale or wrong-kind snapshots before contacting an upstream',async()=>{
  for(const path of ['video','audio']){
    for(const [id,expected] of [['expired',409],[snapshotId,422]]){
      const r=await http('http://127.0.0.1:'+server.address().port+'/api/download/'+path,
        {method:'POST',body:JSON.stringify({url,snapshotId:id})});
      assert.equal(r.status,expected);
    }
  }
});
