import express from 'express';
import cors from 'cors';
import morgan from 'morgan';
import { createProxyMiddleware } from 'http-proxy-middleware';
import dotenv from 'dotenv';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;
const FASTAPI_URL = process.env.FASTAPI_URL || 'http://localhost:8000';

app.use(cors());
app.use(morgan('dev'));

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'bff' });
});

// Proxy /api/v1 requests to FastAPI
app.use(
  createProxyMiddleware({
    target: FASTAPI_URL,
    changeOrigin: true,
    pathFilter: '/api/v1',
    on: {
      proxyReq: (proxyReq, req, res) => {
        // custom logic here
      },
      error: (err, req, res) => {
        console.error('Proxy Error:', err);
        (res as express.Response).status(502).json({ error: 'Bad Gateway' });
      }
    }
  })
);

// Fallback for missing endpoints in BFF
app.use((req, res) => {
  res.status(404).json({ error: 'Endpoint not found in BFF' });
});

app.listen(PORT, () => {
  console.log(`🚀 BFF Server running on http://localhost:${PORT}`);
  console.log(`🔗 Proxying /api/v1 to ${FASTAPI_URL}`);
});
