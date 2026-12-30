const { chromium } = require('playwright');
const fs = require('node:fs/promises');

async function main() {
  const [source, destination, width, height, executablePath] = process.argv.slice(2);
  const browser = await chromium.launch({
    executablePath,
    timeout: 12_000,
    args: ['--no-zygote', '--disable-gpu']
  });
  try {
    const page = await browser.newPage({ viewport: { width: Number(width), height: Number(height) } });
    await page.setContent(await fs.readFile(source, 'utf8'), { waitUntil: 'load', timeout: 12_000 });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: destination, type: 'jpeg', quality: 88, timeout: 10_000 });
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error.message); process.exitCode = 1; });
