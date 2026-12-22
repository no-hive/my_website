import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const result=spawnSync('python3',[fileURLToPath(new URL('./publish.py',import.meta.url)),...process.argv.slice(2)],{stdio:'inherit'});
if(result.error) throw result.error;
process.exit(result.status ?? 1);
