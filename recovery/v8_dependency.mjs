import ts from "typescript";
import fs from "node:fs";
import path from "node:path";
import {gzipSync} from "node:zlib";
const root=process.cwd(), out="audit-output";
fs.mkdirSync(out,{recursive:true});
const config=ts.readConfigFile("tsconfig.json",ts.sys.readFile);
const opts=ts.parseJsonConfigFileContent(config.config,ts.sys,root).options;
const seen=new Map(),edges=[];
const local=f=>f.startsWith(root+"/")&&!f.includes("/node_modules/")&&/\.[cm]?[jt]sx?$/.test(f);
function visit(f) {
  f=path.resolve(f);if(seen.has(f)||!local(f)||!fs.existsSync(f))return;
  const bytes=fs.readFileSync(f);const src=ts.createSourceFile(f,bytes.toString(),ts.ScriptTarget.Latest,true);
  seen.set(f,{file:path.relative(root,f),bytes:bytes.length,gzip:gzipSync(bytes).length});
  function edge(spec,kind) {
    const resolved=ts.resolveModuleName(spec,f,opts,ts.sys).resolvedModule?.resolvedFileName;
    // Resolve SDK exports to built ESM, not type declaration; inspect actual runtime path.
    let target=resolved;
    if(spec==="@winkfold/avatars"||spec.startsWith("@winkfold/avatars/")){
      let sub=spec==="@winkfold/avatars"?"index":spec.slice("@winkfold/avatars/".length);
      let cand=path.join(root,"packages/avatars/dist",sub+".js");if(fs.existsSync(cand))target=cand;
    }
    if(target?.endsWith(".d.ts")){const j=target.replace(/\.d\.ts$/,".js");if(fs.existsSync(j))target=j;}
    edges.push({from:path.relative(root,f),spec,kind,to:target?path.relative(root,target):null});
    if(target)visit(target);
  }
  function scan(n){
    if((ts.isImportDeclaration(n)||ts.isExportDeclaration(n))&&n.moduleSpecifier&&ts.isStringLiteral(n.moduleSpecifier)&&!n.importClause?.isTypeOnly&&!n.isTypeOnly)edge(n.moduleSpecifier.text,"static");
    if(ts.isCallExpression(n)&&n.expression.kind===ts.SyntaxKind.ImportKeyword&&n.arguments[0]&&ts.isStringLiteral(n.arguments[0]))edge(n.arguments[0].text,"dynamic");
    ts.forEachChild(n,scan);
  }scan(src);
}
const entries=["app/library/[pack]/page.tsx","app/library/page.tsx","app/docs/page.tsx","packages/avatars/dist/index.js",...["doodles","blocks","profiles","bloom","stamps","pixels"].map(x=>"packages/avatars/dist/"+x+".js")];
for(const f of entries)visit(f);
const graph={entries,nodes:[...seen.values()],edges};
fs.writeFileSync(out+"/dependency-graph.json",JSON.stringify(graph,null,2));
for(const entry of entries){
 const found=new Set(),queue=[entry];while(queue.length){const f=queue.pop();if(found.has(f))continue;found.add(f);for(const e of edges)if(e.from===f&&e.to&&e.kind==="static")queue.push(e.to);}
 const generated=graph.nodes.filter(n=>found.has(n.file)&&/dist\/generated\/.*\.js$/.test(n.file));
 console.log("V8_DEPENDENCY",JSON.stringify({entry,reachable:found.size,generated:generated.map(n=>n.file),generated_bytes:generated.reduce((a,n)=>a+n.bytes,0)}));
}
console.log("V8_GRAPH",JSON.stringify({nodes:seen.size,edges:edges.length}));
