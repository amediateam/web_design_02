import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';
const acorn=createRequire(process.env.AUDIT_TOOLS+'/package.json')('acorn');
const out='audit-output';fs.mkdirSync(out,{recursive:true});
const u='https://winkfold.akoder.xyz/_next/static/immutable/chunks/';
const names=['08amms5idqzb3.js','11y4q1tl7urwx.js'];const ids=new Set([43369,62826,83793]);const rows=[];
function inspect(text,file){
 const ast=acorn.parse(text,{ecmaVersion:'latest'});
 function walk(n){if(!n||typeof n!=='object')return;if(n.type==='ArrayExpression'){
  const es=n.elements;for(let i=0;i<es.length;i++){const x=es[i];if(x?.type==='Literal'&&ids.has(x.value)){const after=es.slice(i+1,i+5).find(y=>['ArrowFunctionExpression','FunctionExpression'].includes(y?.type));if(after){const body=text.slice(after.start,after.end);rows.push({file,id:x.value,body:body.slice(0,9000)})}}}
 }for(const [k,v] of Object.entries(n)){if(k==='start'||k==='end')continue;if(Array.isArray(v))v.forEach(walk);else if(v&&typeof v==='object')walk(v)}}
 walk(ast);
}
for(const n of names){const r=await fetch(u+n);if(!r.ok)throw Error(String(r.status));inspect(await r.text(),n)}
function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(x=>x.isDirectory()?files(path.join(dir,x.name)):[path.join(dir,x.name)])}
for(const f of files('.next/static').filter(x=>x.endsWith('.js'))){const s=fs.readFileSync(f,'utf8');if([...ids].some(i=>s.includes(String(i))))inspect(s,f)}
const markers=['getAssetTokenQuery','getAssetToken','getDeploymentIdQuery'];
const sources=[];
for(const f of files('node_modules/next/dist').filter(x=>x.endsWith('.js')&&!x.includes('/compiled/'))){const s=fs.readFileSync(f,'utf8');if(markers.some(m=>s.includes(m))&&s.length<100000){const hits=s.split('\n').filter(x=>markers.some(m=>x.includes(m))).slice(0,12);if(hits.length)sources.push({file:f,hits})}}
fs.writeFileSync(out+'/semantic-followup.json',JSON.stringify({rows,sources},null,2));for(const x of rows)console.log('MODULE_BODY',JSON.stringify(x));for(const x of sources.slice(0,20))console.log('FRAMEWORK_SOURCE',JSON.stringify(x));
