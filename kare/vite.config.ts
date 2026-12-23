import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { cpSync } from 'node:fs'

export default defineConfig({
  base: './',
  plugins: [
    react(),
    {
      name: 'marka-dosyalari',
      writeBundle({dir}) {
        for (const path of ['brand.html', 'assets', 'docs', 'arac', 'png']) {
          cpSync(path, (dir ?? 'dist') + '/' + path, {recursive:true})
        }
      }
    }
  ]
})

