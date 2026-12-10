// Materialize pinned upstream source without installing or executing it.
import {readFileSync, existsSync, mkdirSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {resolve, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const manifest = JSON.parse(readFileSync(resolve(root,'integration/donors.json'),'utf8'));
function git(args,cwd=root,capture=false) {
  const r=spawnSync('git',args,{cwd,encoding:'utf8',stdio:capture?'pipe':'inherit'});
  if(r.status!==0) throw new Error('git '+args.join(' ')+' failed: '+(r.stderr??r.error??r.status));
  return r.stdout?.trim();
}
let failures=0;
for(const d of manifest.donors) {
  try {
    const dest=resolve(root,d.path);
    if(!dest.startsWith(root+'/donors/')) throw new Error('Invalid destination');
    if(!existsSync(resolve(dest,'.git'))) {
      mkdirSync(dest,{recursive:true});
      git(['init'],dest);
      git(['remote','add','origin',d.url],dest);
    } else {
      const origin=git(['remote','get-url','origin'],dest,true);
      if(origin!==d.url && origin!==d.url.replace(/\.git$/,'')) throw new Error('Existing donor remote differs');
      if(git(['status','--porcelain'],dest,true)) throw new Error('Existing donor is dirty; will not overwrite');
    }
    git(['fetch','--depth=1','origin',d.commit],dest);
    git(['checkout','--detach',d.commit],dest);
    if(git(['rev-parse','HEAD'],dest,true)!==d.commit) throw new Error('Commit mismatch');
    for(const p of d.entrypoints) if(!existsSync(resolve(dest,p))) throw new Error('Missing entrypoint '+p);
    console.log('SOURCE READY',d.path,d.commit);
  } catch(e) { failures++; console.error('SOURCE NOT READY',d.path,e.message); }
}
if(failures) process.exitCode=1;
