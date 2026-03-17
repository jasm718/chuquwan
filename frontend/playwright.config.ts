import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  use: {
    baseURL: "http://127.0.0.1:4173",
    headless: true,
    channel: "chrome",
  },
  webServer: [
    {
      command: "pnpm dev --host 127.0.0.1 --port 4173",
      port: 4173,
      reuseExistingServer: true,
      timeout: 120_000,
    },
    {
      command:
        'zsh -lc \'export PATH="/Users/jasm/.local/bin:$PATH"; uv run uvicorn app.main:app --host 127.0.0.1 --port 8000\'',
      cwd: "../backend",
      port: 8000,
      reuseExistingServer: true,
      timeout: 120_000,
    },
  ],
});
