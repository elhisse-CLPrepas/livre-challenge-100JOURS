import {build,createServer} from 'vite';
import {fileURLToPath} from 'node:url';
const watcher=await build({build:{watch:{}}});
const server=await createServer({configFile:fileURLToPath(new URL('../vite.config.mjs',import.meta.url)),root:fileURLToPath(new URL('../dist/',import.meta.url)),server:{host:'127.0.0.1',port:5188,strictPort:true}});await server.listen();server.printUrls();
async function close(){await server.close();await watcher.close();process.exit(0)}
process.on('SIGINT',close);process.on('SIGTERM',close);
