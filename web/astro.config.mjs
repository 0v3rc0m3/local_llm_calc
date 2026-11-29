// @ts-check
import { defineConfig } from 'astro/config';

import tailwindcss from '@tailwindcss/vite';

import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://local-llm-calc.0v3rc0m3.workers.dev',
  vite: {
    plugins: [tailwindcss()]
  },

  integrations: [sitemap()]
});