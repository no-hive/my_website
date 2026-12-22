// Run from any directory: node blog/scripts/sync-status.mjs
// Edit each article's metadata.json draft boolean, then run this script.
import {readFileSync,writeFileSync,readdirSync,existsSync} from 'node:fs';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
const listPath=join(root,'index.html');
let list=readFileSync(listPath,'utf8');
for(const dir of readdirSync(root,{withFileTypes:true}).filter(d=>d.isDirectory())){
 const meta=join(root,dir.name,'metadata.json'),page=join(root,dir.name,'index.html');
 if(!existsSync(meta)||!existsSync(page))continue;
 const p=JSON.parse(readFileSync(meta,'utf8'));
 if(typeof p.draft!=='boolean'||p.slug!==dir.name||(!p.draft&&!/^\d{4}-\d{2}-\d{2}$/.test(p.date||'')))throw Error('Invalid metadata: '+dir.name);
 const label=p.draft?'Draft':p.date.split('-').reverse().join('-');
 list=list.replace(/<a class="project-card"[\s\S]*?<\/a>/g,m=>m.includes('href="blog/'+p.slug+'/"')?m.replace(/<span class="project-year">[^<]*<\/span>/,'<span class="project-year">'+label+'</span>'):m);
 let html=readFileSync(page,'utf8');
 const status=p.draft?'<span class="article-status">Draft</span>':'<time datetime="'+p.date+'">'+label+'</time>';
 html=html.replace(/(<div class="article-meta">[\s\S]*?<a rel="author"[^>]*>no-hive<\/a>)[\s\S]*?<\/div>/,'$1<span aria-hidden="true">·</span>'+status+'</div>');
 if(p.draft)html=html.replace(/<meta name="robots" content="[^"]*">/,'<meta name="robots" content="noindex,follow">');
 writeFileSync(page,html);
}
writeFileSync(listPath,list);
