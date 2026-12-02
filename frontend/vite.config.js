import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": {
        // Port 8000 is occupied by a stale development process on this
        // machine. The healthy CampusConnect API is served on 8001.
        target: "http://127.0.0.1:8001",
        changeOrigin: true,
      },
    },
  }
})

