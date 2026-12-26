import { defineConfig } from 'vite';
export default defineConfig({ server: { port: 5200, strictPort: true }, preview: { port: 4200 }, build: { target: 'es2022', assetsInlineLimit: 0, chunkSizeWarningLimit: 1500, rollupOptions: { input: { main: 'index.html', legal: 'legal.html', terms: 'terms.html', privacy: 'privacy.html' } } } });
