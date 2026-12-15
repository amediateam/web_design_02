import {performance} from "node:perf_hooks";
import {writeFileSync,mkdirSync} from "node:fs";
import {ALL_AVATARS,buildAvatarSvg,PROFILES_REACTION_CSS} from "../packages/avatars/dist/core.js";
const rows=[];
for(const pack of ["doodles","blocks","profiles","bloom","stamps","pixels"]){
 const pool=ALL_AVATARS.filter(x=>x.pack===pack);
 const opts=pool.map(x=>({name:x.name,avatar:x.id,size:56,motion:"hover",interactive:true,shape:"auto"}));
 for(const o of opts){const a=buildAvatarSvg(ALL_AVATARS,o,PROFILES_REACTION_CSS,false),b=buildAvatarSvg(pool,o,PROFILES_REACTION_CSS,false);if(JSON.stringify(a)!==JSON.stringify(b))throw Error("render differs "+o.avatar);}
 const timings=[];
 for(let n=0;n<6;n++)for(const [mode,registry] of (n%2?[["scoped",pool],["all",ALL_AVATARS]]:[["all",ALL_AVATARS],["scoped",pool]])){
  let bytes=0;const t=performance.now();for(let r=0;r<100;r++)for(const o of opts){const x=buildAvatarSvg(registry,o,PROFILES_REACTION_CSS,false);bytes+=x.innerMarkup.length;}
  if(n)timings.push({mode,sample:n,ms:performance.now()-t,markup_units:bytes});
 }
 const med=mode=>timings.filter(x=>x.mode===mode).map(x=>x.ms).sort((a,b)=>a-b)[2];
 const r={pack,count:pool.length,exact:opts.length,all_ms:med("all"),scoped_ms:med("scoped"),timings};rows.push(r);console.log("V8_SVG_COST",JSON.stringify(r));
}
mkdirSync("audit-output",{recursive:true});writeFileSync("audit-output/svg-cost.json",JSON.stringify(rows,null,2));
