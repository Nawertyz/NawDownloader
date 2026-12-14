// Fixed-origin edge gateway. No credentials, arbitrary proxy targets or bypasses.
const ORIGIN = 'https://naw-downloader-api.onrender.com';
const GET = new Set(['/preview','/api/capabilities','/health/origin']);
const POST = new Set(['/api/inspect','/api/shortcut/inspect','/api/download/image','/api/download/images','/api/download/video','/api/download/audio','/api/resolve']);
const MAX_BODY = 8192;
function json(value,status=200,extra={}) {
  return new Response(JSON.stringify(value),{status,headers:{'content-type':'application/json; charset=utf-8','cache-control':'no-store','x-content-type-options':'nosniff',...extra}});
}
async function boundedBody(request) {
  const length = request.headers.get('content-length');
  if(length && Number(length)>MAX_BODY) return null;
  if(!request.body) return '';
  const reader=request.body.getReader(),chunks=[];
  let total=0;
  try {
    while(true) {
      const {done,value}=await reader.read();
      if(done)break;
      total+=value.byteLength;
      if(total>MAX_BODY){await reader.cancel();return null}
      chunks.push(value);
    }
  } finally {reader.releaseLock()}
  const bytes=new Uint8Array(total);let offset=0;
  for(const chunk of chunks){bytes.set(chunk,offset);offset+=chunk.byteLength}
  return new TextDecoder().decode(bytes);
}
export function compactInspection(data) {
  if(!data || data.ok!==true) return {ok:false,error:data?.error||'INSPECTION_FAILED',message:data?.message||'Không thể phân tích liên kết.'};
  const items=Array.isArray(data.items)?data.items.map(x=>({
    index:x.index,id:x.id,title:x.title,kind:x.kind,thumbnail:x.thumbnail,
    downloadable:x.downloadable===true,watermarkVerified:x.watermarkVerified===true
  })):[];
  return {ok:true,platform:data.platform,detectedType:data.detectedType,
    mediaCount:items.length,downloadReady:data.downloadReady===true,
    snapshotId:data.snapshotId,items,message:data.message};
}
export async function handle(request, fetcher=fetch) {
  const incoming=new URL(request.url),path=incoming.pathname;
  if(request.method==='GET' && (path==='/'||path==='/health'))
    return json({ok:true,service:'Naw Downloader Edge',originStatus:'not_checked'});
  if(!GET.has(path)&&!POST.has(path))return json({ok:false,error:'NOT_FOUND'},404);
  if((GET.has(path)&&request.method!=='GET')||(POST.has(path)&&request.method!=='POST'))
    return json({ok:false,error:'METHOD_NOT_ALLOWED'},405,{allow:GET.has(path)?'GET':'POST'});
  let body;
  if(request.method==='POST'){
    if(!(request.headers.get('content-type')||'').toLowerCase().includes('application/json'))
      return json({ok:false,error:'JSON_REQUIRED'},415);
    body=await boundedBody(request);
    if(body===null)return json({ok:false,error:'REQUEST_TOO_LARGE'},413);
    try{const data=JSON.parse(body);if(!data||typeof data.url!=='string')throw Error('url required')}
    catch{return json({ok:false,error:'INVALID_JSON_OR_URL'},400)}
  }
  const compact=path==='/api/shortcut/inspect';
  const target=new URL(compact?'/api/inspect':path==='/health/origin'?'/health':path,ORIGIN);
  if(path==='/preview')target.search=incoming.search;
  const start=Date.now();
  let response;
  try{
    response=await fetcher(target.href,{
      method:request.method,body,redirect:'manual',
      headers:request.method==='POST'?{'content-type':'application/json','accept':'*/*'}:{'accept':'*/*'},
      signal:AbortSignal.timeout(110000)
    });
  }catch{return json({ok:false,error:'ORIGIN_UNAVAILABLE',message:'Máy chủ xử lý chưa phản hồi. Vui lòng thử lại.'},502)}
  if(response.status>=300&&response.status<400){
    await response.body?.cancel();
    return json({ok:false,error:'ORIGIN_REDIRECT'},502);
  }
  const headers=new Headers();
  for(const key of ['content-type','content-disposition','content-security-policy','retry-after']){
    const value=response.headers.get(key);if(value)headers.set(key,value);
  }
  headers.set('cache-control','no-store');
  headers.set('x-content-type-options','nosniff');
  headers.set('server-timing','origin;dur='+Math.max(0,Date.now()-start));
  if(compact){
    try{return json(compactInspection(await response.json()),response.status,{'server-timing':headers.get('server-timing')})}
    catch{return json({ok:false,error:'ORIGIN_INVALID_RESPONSE',message:'Máy chủ không trả về JSON hợp lệ.'},502)}
  }
  // Stream files without buffering or transforming bytes; origin validates eligibility.
  return new Response(response.body,{status:response.status,headers});
}
export default {fetch(request){return handle(request)}};
