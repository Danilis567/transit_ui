import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { cpSync } from 'node:fs'

export default defineConfig({
  base: './',
  plugins: [
    react(),
    {name:'sunum',configureServer(server){server.middlewares.use((req,res,next)=>{if(req.url==='/logo'){res.writeHead(302,{Location:'/logo/'});res.end()}else next()})}},
    {
      name: 'marka-dosyalari',
      writeBundle({dir}) {
        for (const path of ['brand.html', 'assets', 'docs', 'arac', 'png', 'logo']) {
          cpSync(path, (dir ?? 'dist') + '/' + path, {recursive:true})
        }
      }
    }
  ]
})


