// Fixed-origin gateway. No arbitrary URLs, credentials, or bypass of origin checks.
const ORIGIN = 'https://naw-downloader-api.onrender.com';
const POST = new Set(['/api/inspect','/api/shortcut/inspect','/api/download/image','/api/download/images','/api/download/video','/api/download/audio']);
const GET = new Set(['/preview','/api/capabilities','/origin-health']);
const MAX_BODY = 8192;
const json = (value,status=200) => new Response(JSON.stringify(value),{status,headers:{'content-type':'application/json; charset=utf-8','cache-control':'no-store','x-content-type-options':'nosniff'}});
function fail(error,message,status){return json({ok:false,success:0,error,message,items:[],mediaCount:0},status);}
export function compactInspection(value){
 const items=Array.isArray(value?.items)?value.items.filter(x=>Number.isInteger(x.index)&&x.index>0).map(x=>({
   index:x.index,id:String(x.id??x.index),title:String(x.title??'Media'),kind:x.kind,
   thumbnail:typeof x.thumbnail==='string'?x.thumbnail:null,downloadable:x.downloadable===true,
   watermarkVerified:x.watermarkVerified===true
 })): [];
 const ok=value?.ok===true&&items.length>0;
 return {ok,success:ok?1:0,platform:value?.platform??null,
   detectedType:value?.detectedType??'unknown',mediaCount:items.length,items,
   snapshotId:typeof value?.snapshotId==='string'?value.snapshotId:null,
   error:ok?null:(value?.error??'NO_MEDIA'),
   message:value?.message??(ok?'Đã phân tích liên kết.':'Không tìm thấy nội dung phù hợp.')};
}
async function readLimited(request){
 const length=Number(request.headers.get('content-length')||0);
 if(length>MAX_BODY)throw new RangeError('too large');
 const reader=request.body?.getReader();
 if(!reader)return '';
 const decoder=new TextDecoder();let total=0,body='';
 try{while(true){const {done,value}=await reader.read();if(done)break;
 total+=value.byteLength;if(total>MAX_BODY){await reader.cancel();throw new RangeError('too large');}
 body+=decoder.decode(value,{stream:true});}return body+decoder.decode();}
 finally{reader.releaseLock();}
}
export async function handle(request,fetcher=fetch){
 const url=new URL(request.url),path=url.pathname;
 if(request.method==='GET'&&(path==='/'||path==='/health'))return json({ok:true,name:'Naw Downloader',gateway:'cloudflare-workers',origin:'Render',status:'online'});
 const isPost=request.method==='POST'&&POST.has(path);
 if(!isPost&&!(request.method==='GET'&&GET.has(path)))return fail('NOT_FOUND','Đường dẫn không được hỗ trợ.',404);
 let body;
 if(isPost){
  try{body=await readLimited(request);}
  catch{return fail('REQUEST_TOO_LARGE','Yêu cầu vượt giới hạn.',413);}
  try{const value=JSON.parse(body);if(typeof value?.url!=='string'||!value.url.trim())throw Error();}
  catch{return fail('INVALID_JSON','Cần JSON chứa trường url.',400);}
 }
 const upstreamPath=path==='/api/shortcut/inspect'?'/api/inspect':path==='/origin-health'?'/health':path;
 const target=new URL(upstreamPath,ORIGIN);
 if(path==='/preview')target.search=url.search;
 try{
   const response=await fetcher(target.href,{method:request.method,
     headers:isPost?{'content-type':'application/json'}:{},body,redirect:'manual'});
   if(response.status>=300&&response.status<400)return fail('ORIGIN_REDIRECT','Máy chủ chuyển hướng ngoài dự kiến.',502);
   if(path==='/api/shortcut/inspect'){
     if(!response.headers.get('content-type')?.includes('application/json'))return fail('ORIGIN_UNAVAILABLE','Máy chủ phân tích chưa sẵn sàng.',503);
     const value=compactInspection(await response.json());
     return json(value,response.ok?200:response.status);
   }
   if(isPost&&!response.ok&&!response.headers.get('content-type')?.includes('application/json'))
      return fail('ORIGIN_UNAVAILABLE','Máy chủ xử lý chưa sẵn sàng.',503);
   const headers=new Headers();
   for(const name of ['content-type','content-disposition','content-security-policy','x-content-type-options']) {
    const value=response.headers.get(name);if(value)headers.set(name,value);
   }
   headers.set('cache-control','no-store');
   // Pass binary streams through; never buffer video/audio/ZIP in Worker memory.
   return new Response(response.body,{status:response.status,headers});
 }catch{return fail('ORIGIN_UNAVAILABLE','Không kết nối được máy chủ xử lý. Vui lòng thử lại.',503);}
}
export default {fetch(request){return handle(request);}};
