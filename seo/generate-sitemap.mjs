// Usage: node seo/generate-sitemap.mjs [published-paths.json] > sitemap.xml
// Input is an array of verified canonical paths, optionally with real lastmod.
import {readFileSync} from 'node:fs';
const origin='https://no-hive.gwei.limo';
const entries=[{path:'/'},{path:'/experience/'},{path:'/articles/'},{path:'/contact/'},...(process.argv[2]?JSON.parse(readFileSync(process.argv[2],'utf8')):[])];
const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const seen=new Set();
const rows=entries.map(({path,lastmod})=>{
 if(!/^\/(?:[a-z0-9-]+\/)*$/.test(path)||seen.has(path))throw Error('Invalid or duplicate path: '+path);
 seen.add(path);
 if(lastmod && (!/^\d{4}-\d{2}-\d{2}$/.test(lastmod)||!Number.isFinite(Date.parse(lastmod))))throw Error('Invalid lastmod');
 return '  <url><loc>'+escape(origin+path)+'</loc>'+(lastmod?'<lastmod>'+lastmod+'</lastmod>':'')+'</url>';
});
console.log('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+rows.join('\n')+'\n</urlset>');
