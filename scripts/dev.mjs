import {build,createServer} from 'vite';
import {fileURLToPath} from 'node:url';
const watcher=await build({build:{watch:{}}});
const server=await createServer({configFile:false,root:fileURLToPath(new URL('../dist/',import.meta.url)),base:'./',publicDir:false,cacheDir:fileURLToPath(new URL('../node_modules/.vite-dev/',import.meta.url)),server:{host:'127.0.0.1',port:5188,strictPort:true}});await server.listen();server.printUrls();
async function close(){await server.close();await watcher.close();process.exit(0)}
process.on('SIGINT',close);process.on('SIGTERM',close);
