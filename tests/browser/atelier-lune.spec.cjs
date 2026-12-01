const { test, expect } = require('@playwright/test');
const fs = require('node:fs');
const http = require('node:http');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');

const root = path.resolve(__dirname, '../..');

test('une copie neuve affiche la page fictive et reste utilisable au clavier', async ({ page }, testInfo) => {
  const temporary = fs.mkdtempSync(path.join(os.tmpdir(), 'framework-browser-'));
  const destination = path.join(temporary, 'projet-neuf');
  let server;
  try {
    execFileSync('python3', [path.join(root, 'scripts/nouveau_projet.py'), destination]);
    expect(fs.existsSync(path.join(destination, '.git'))).toBe(false);
    expect(fs.existsSync(path.join(destination, '.env'))).toBe(false);

    const html = path.join(destination, 'exemples/atelier-lune/index.html');
    server = http.createServer((request, response) => {
      if (request.url !== '/') {
        response.writeHead(404);
        response.end();
        return;
      }
      response.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      fs.createReadStream(html).pipe(response);
    });
    await new Promise((resolve, reject) => {
      server.once('error', reject);
      server.listen(0, '127.0.0.1', resolve);
    });

    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const response = await page.goto(`http://127.0.0.1:${server.address().port}/`);
    expect(response.status()).toBe(200);
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('Atelier Lune');
    await expect(page.getByRole('region', { name: 'Services' }).getByRole('heading', { level: 2 })).toHaveText([
      'Crevaison', 'Réglages', 'Entretien',
    ]);
    const contact = page.getByRole('link', { name: 'Écrire à l’atelier (adresse fictive)' });
    await expect(contact).toHaveAttribute('href', 'mailto:exemple@example.invalid');
    await page.keyboard.press('Tab');
    await expect(contact).toBeFocused();
    expect(await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)).toBeLessThanOrEqual(1);
    expect(errors).toEqual([]);
    await page.screenshot({ path: testInfo.outputPath(`${testInfo.project.name}.png`), fullPage: true });
  } finally {
    if (server?.listening) await new Promise(resolve => server.close(resolve));
    fs.rmSync(temporary, { recursive: true, force: true });
  }
});
