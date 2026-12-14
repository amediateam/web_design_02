import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import {createRequire} from 'node:module';
const require=createRequire(process.env.AUDIT_TOOLS+'/package.json');const acorn=require('acorn');
const base='https://winkfold.akoder.xyz',out='audit-output';fs.mkdirSync(out,{recursive:true});
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const walk=(dir)=>fs.readdirSync(dir,{withFileTypes:true}).flatMap(x=>x.isDirectory()?walk(path.join(dir,x.name)):[path.join(dir,x.name)]);
const files=walk('.next/static').filter(x=>x.endsWith('.js'));const local=files.map(f=>({file:f,text:fs.readFileSync(f,'utf8')}));
const pattern=/(?:(?:\/_next\/)?static\/(?:immutable\/)?chunks\/|(?:\.\/)?chunks\/)[A-Za-z0-9_.~/-]+\.js(?![A-Za-z0-9.])/g;
const paths=['/','/docs','/docs/boring-avatars-alternative','/library',...['doodles','blocks','profiles','bloom','stamps','pixels'].map(p=>'/library/'+p),'/sponsor',...['title','doodles','blocks','profiles','bloom','stamps','pixels'].map(p=>'/sponsor/checkout/'+p)];
const queue=paths.map(p=>base+p),visited=new Set(),prod=[],edges=[];
while(queue.length&&visited.size<140){const u=queue.shift();if(visited.has(u))continue;visited.add(u);try{const r=await fetch(u,{signal:AbortSignal.timeout(15000)});if(!r.ok)continue;const text=await r.text();for(const ref of new Set(text.replaceAll('\\/','/').match(pattern)||[])){const v=base+(ref.startsWith('/_next/')?ref:ref.startsWith('static/')?'/_next/'+ref:'/_next/static/immutable/'+ref.replace(/^\.\//,''));edges.push([u,v]);if(!visited.has(v))queue.push(v)}if(u.endsWith('.js'))prod.push({file:u,text})}catch(e){console.log('FETCH_ERROR',u,String(e))}}
function modules(text){
 const ast=acorn.parse(text,{ecmaVersion:'latest',sourceType:'script',allowHashBang:true});const result=[];
 // Turbopack registration arrays may use [chunk,id,factory,id,factory] or groups of IDs followed by a factory.
 function visit(node){
   if(!node||typeof node!=='object')return;
   if(node.type==='CallExpression'&&node.callee?.type==='MemberExpression'&&node.callee.property?.name==='push'){
     for(const arg of node.arguments||[]){if(arg.type!=='ArrayExpression')continue;const es=arg.elements;let ids=[];
       for(const el of es){if(!el)continue;if(el.type==='Literal'&&typeof el.value==='number'){ids.push(String(el.value));continue}
         if(['FunctionExpression','ArrowFunctionExpression'].includes(el.type)&&ids.length){const body=text.slice(el.start,el.end);for(const id of ids)result.push({id,body,hash:sha(body),start:el.start,end:el.end});ids=[]}
         else if(el.type!=='Literal')ids=[];
       }
     }
   }
   for(const [k,v] of Object.entries(node))if(!['start','end','loc'].includes(k)){if(Array.isArray(v))v.forEach(visit);else if(v&&typeof v==='object')visit(v)}
 }visit(ast);return result;
}
const registry={production:[],local:[]},parseErrors=[];
for(const [side,arr] of [['production',prod],['local',local]])for(const f of arr){try{const ms=modules(f.text);registry[side].push({file:f.file,sha256:sha(f.text),bytes:Buffer.byteLength(f.text),modules:ms.map(({body,...m})=>m)});f.modules=ms}catch(e){parseErrors.push({side,file:f.file,error:String(e)});f.modules=[]}}
const localById=new Map();for(const f of local)for(const m of f.modules||[]){if(!localById.has(m.id))localById.set(m.id,[]);localById.get(m.id).push({...m,file:f.file})}
const productionIds=new Set(),exactIds=new Set(),unmatchedIds=new Set(),changed=[];
for(const f of prod)for(const m of f.modules||[]){productionIds.add(m.id);const candidates=localById.get(m.id)||[];if(candidates.some(x=>x.hash===m.hash))exactIds.add(m.id);else if(!candidates.length)unmatchedIds.add(m.id);else changed.push({id:m.id,production:f.file,local:candidates.map(x=>x.file),production_body:m.body,local_body:candidates[0].body})}
const targetNames=['08amms5idqzb3.js','11y4q1tl7urwx.js'];const target=[];
for(const f of prod.filter(x=>targetNames.some(n=>x.file.endsWith(n)))){for(const m of f.modules||[]){const cs=localById.get(m.id)||[];if(!cs.some(c=>c.hash===m.hash))target.push({chunk:f.file,id:m.id,status:cs.length?'CHANGED_FACTORY':'MISSING_ID',production_body:m.body,local_body:cs[0]?.body??null})}}
const summary={public_paths:paths.length,visited:visited.size,queue_remaining:queue.length,production_js:prod.length,local_js:local.length,production_module_ids:productionIds.size,local_module_ids:localById.size,exact_factory_ids:exactIds.size,production_ids_missing_local:unmatchedIds.size,changed_factory_occurrences:changed.length,parse_errors:parseErrors.length,target_deltas:target.length};
fs.writeFileSync(out+'/runtime-modules.json',JSON.stringify({summary,registry,parseErrors,edges,changed_ids:changed.map(({production_body,local_body,...x})=>x),missing_ids:[...unmatchedIds]},null,2));fs.writeFileSync(out+'/target-semantic-deltas.json',JSON.stringify(target,null,2));
console.log('MODULE_SUMMARY',JSON.stringify(summary));for(const x of target){console.log('TARGET_DELTA',JSON.stringify({...x,production_body:x.production_body.slice(0,3500),local_body:x.local_body?.slice(0,3500)}))}
if(!productionIds.size||!localById.size)process.exitCode=1;
