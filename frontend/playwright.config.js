import { defineConfig } from "@playwright/test";
export default defineConfig({
  testDir: "./e2e",
  workers: 1,
  timeout: 45000,
  use: {
    baseURL: "http://127.0.0.1:5128",
    viewport: { width: 1360, height: 960 },
  },
  webServer: {
    command: '"' + (process.env.PYTHON_EXE || "python") + '" -m scripts.smoke',
    cwd: "..",
    url: "http://127.0.0.1:5128/healthz",
    timeout: 90000,
  },
});
