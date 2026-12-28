import {defineConfig} from 'vite';
import {fileURLToPath} from 'node:url';
const at=p=>fileURLToPath(new URL(p,import.meta.url));
export default defineConfig(()=>({
  root:at('./'),base:'./',publicDir:false,
  server:{host:'127.0.0.1',port:5188,strictPort:true},
  preview:{host:'127.0.0.1',port:5188,strictPort:true},
  build:{outDir:at('./dist/'),emptyOutDir:false,minify:false,
    lib:{entry:at('./src/app.js'),name:'ChallengeLivre',formats:['iife'],fileName:()=> 'app.js',cssFileName:'style'},
    rollupOptions:{output:{inlineDynamicImports:true}}
  }
}));
