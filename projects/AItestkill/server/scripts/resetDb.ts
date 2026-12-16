import 'dotenv/config';
import { createDbConnector } from '../connectors/index.js';

async function main(): Promise<void> {
  const connector = createDbConnector();
  await connector.init();
  await connector.clearScores();
  const health = await connector.healthCheck();
  await connector.close?.();

  const port = Number(process.env.PORT) || 3001;
  try {
    await fetch(`http://127.0.0.1:${port}/api/scores/refresh`, {
      method: 'POST',
      signal: AbortSignal.timeout(1500),
    });
  } catch {
    // Server may not be running during terminal reset.
  }

  console.log(`DB reset completed (mode: ${health.mode})`);
}

main().catch((error) => {
  console.error('DB reset failed:', error);
  process.exit(1);
});
