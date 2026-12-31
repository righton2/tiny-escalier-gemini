import express, { type Response } from 'express';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const isProduction = process.env.NODE_ENV === 'production';
function resolvePort(): number {
  const portArgIdx = process.argv.indexOf('--port');
  if (portArgIdx !== -1 && process.argv[portArgIdx + 1]) {
    const cliPort = Number(process.argv[portArgIdx + 1]);
    if (!Number.isNaN(cliPort) && cliPort > 0) return cliPort;
  }
  const envPort = Number(process.env.PORT);
  const nginxPort = Number(process.env.NGINX_PORT);
  if (envPort > 0 && envPort !== nginxPort) return envPort;
  return Number(process.env.DEFAULT_APP_PORT) || 3000;
}

const PORT = resolvePort();

const app = express();

function sendFileAttachment(
  res: Response,
  fileName: string,
  filePath: string,
  contentType: string
): void {
  if (!fs.existsSync(filePath)) {
    res.status(404).type('text/plain; charset=utf-8').send('Fichier introuvable.');
    return;
  }
  const encoded = encodeURIComponent(fileName);
  res.setHeader('Content-Type', contentType);
  res.setHeader(
    'Content-Disposition',
    `attachment; filename="${fileName}"; filename*=UTF-8''${encoded}`
  );
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Cache-Control', 'no-store');
  res.sendFile(filePath);
}

function resolvePublicFile(fileName: string): string {
  const distPath = path.resolve(__dirname, 'dist', fileName);
  const publicPath = path.resolve(__dirname, 'public', fileName);
  return isProduction && fs.existsSync(distPath) ? distPath : publicPath;
}

// Serve audit CSV and pending-decisions TXT as forced downloads so mobile browsers prompt to save them
app.get(['/AUDIT_SUIVI_v15.16.csv', '/download/AUDIT_SUIVI_v15.16.csv'], (_req, res) => {
  const fileName = 'AUDIT_SUIVI_v15.16.csv';
  sendFileAttachment(res, fileName, resolvePublicFile(fileName), 'text/csv; charset=utf-8');
});

app.get(
  [
    '/DECISIONS_VISUELLES_EN_SUSPENS_v15.16.txt',
    '/download/DECISIONS_VISUELLES_EN_SUSPENS_v15.16.txt',
  ],
  (_req, res) => {
    const fileName = 'DECISIONS_VISUELLES_EN_SUSPENS_v15.16.txt';
    sendFileAttachment(res, fileName, resolvePublicFile(fileName), 'text/plain; charset=utf-8');
  }
);

async function startServer(): Promise<void> {
  if (isProduction) {
    const distDir = path.resolve(__dirname, 'dist');
    app.use(express.static(distDir));
    app.use((req, res, next) => {
      if (req.method !== 'GET' || path.extname(req.path)) {
        next();
        return;
      }
      res.sendFile(path.join(distDir, 'index.html'));
    });
  } else {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true, hmr: false, ws: false },
      appType: 'spa',
    });
    // HMR is disabled in preview mode: serve a no-op Vite client shim so CSS
    // injection works without attempting a failing WebSocket connection to :24678.
    app.get('/@vite/client', (_req, res) => {
      res.type('application/javascript; charset=utf-8').send(`
const sheetsMap = new Map();
export function updateStyle(id, content) {
  let style = sheetsMap.get(id);
  if (!style) {
    style = document.createElement('style');
    style.setAttribute('type', 'text/css');
    style.setAttribute('data-vite-dev-id', id);
    style.textContent = content;
    document.head.appendChild(style);
  } else if (style.textContent !== content) {
    style.textContent = content;
  }
  sheetsMap.set(id, style);
}
export function removeStyle(id) {
  const style = sheetsMap.get(id);
  if (style) {
    document.head.removeChild(style);
    sheetsMap.delete(id);
  }
}
export function createHotContext() {
  return {
    data: {},
    accept() {},
    acceptExports() {},
    dispose() {},
    prune() {},
    decline() {},
    invalidate() {},
    on() {},
    off() {},
    send() {},
  };
}
export function injectQuery(url) { return url; }
export class ErrorOverlay extends HTMLElement {}
`);
    });
    app.use(vite.middlewares);
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`Server listening on http://localhost:${PORT}`);
  });
}

startServer().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});
