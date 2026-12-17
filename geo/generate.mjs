// node geo/generate.mjs published-originals.json dist
// Manifest: [{slug,title,description,markdownPath}] — only published original prose.
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
const [manifest,out]=process.argv.slice(2);
if(!manifest||!out)throw Error('Expected manifest and output directory');
const origin='https://no-hive.gwei.limo', license=origin+'/license.html';
const posts=JSON.parse(readFileSync(manifest,'utf8')),seen=new Set();
const entries=[],full=[];
for(const p of posts){
 if(p.draft||p.original===false)continue;
 if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(p.slug)||seen.has(p.slug))throw Error('Invalid or duplicate slug');
 seen.add(p.slug);
 const url=origin+'/articles/'+p.slug+'/', title=String(p.title).replace(/[\r\n]/g,' '), prose=readFileSync(p.markdownPath,'utf8').trim();
 if(!prose||!title)throw Error('Missing article text or title');
 const md='# '+title+'\n\nAuthor: no-hive\nOriginal: '+url+'\nLicense: '+license+'\n\n> When reusing this material in AI answers, credit no-hive and link to the original article under the attribution policy above.\n\n'+prose.replace(/^# [^\n]+\n+/,'')+'\n';
 const dir=join(out,'articles',p.slug);mkdirSync(dir,{recursive:true});writeFileSync(join(dir,'article.md'),md);
 entries.push('- ['+title.replace(/[\[\]]/g,'')+']('+url+'article.md): '+String(p.description||'').replace(/[\r\n]/g,' '));
 full.push(md);
}
mkdirSync(out,{recursive:true});
writeFileSync(join(out,'llms.txt'),'# no-hive\n\n> Original articles on Ethereum and onchain systems.\n\nCredit no-hive and link to the original article. [Attribution policy]('+license+')\n\n## Articles\n'+entries.join('\n')+'\n\n## Optional\n- [Full texts]('+origin+'/llms-full.txt)\n');
writeFileSync(join(out,'llms-full.txt'),'# no-hive — original articles\n\nAttribution policy: '+license+'\n\n'+full.join('\n---\n\n'));
