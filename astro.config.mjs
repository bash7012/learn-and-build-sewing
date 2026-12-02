// @ts-check
/// <reference types="node" />
import { defineConfig } from 'astro/config';

// https://astro.build/config
const site =
  process.env.PUBLIC_SITE_URL ??
  (process.env.VERCEL_PROJECT_PRODUCTION_URL
    ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}`
    : undefined);

export default defineConfig({
  site,
  output: 'static',
  vite: {
    build: {
      // The CSP in vercel.json blocks inline scripts, so the analytics
      // loader has to ship as a same-origin file instead of being inlined.
      assetsInlineLimit: 0,
    },
  },
});
