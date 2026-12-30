const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const root=process.env.POO_ROOT||path.resolve(__dirname,'..'),artifacts=process.env.POO_TEST_ARTIFACTS||fs.mkdtempSync(path.join(require('node:os').tmpdir(),'poo-review-'));
fs.mkdirSync(artifacts,{recursive:true});let browser;
(async()=>{
 browser=await chromium.launch({executablePath:process.env.POO_BROWSER_PATH||(process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe':undefined),headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[],remote=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url());});
 const slugs=fs.readdirSync(path.join(root,'pratica')).filter(n=>/^\d\d_/.test(n)&&fs.existsSync(path.join(root,'pratica',n,'exemplos'))).sort();assert.equal(slugs.length,17);
 for(const [i,slug]of slugs.entries()){
  await page.goto(pathToFileURL(path.join(root,'cadernos',slug+'.html')).href);
  const lab=page.locator('[data-poo-lab]');assert.equal(await lab.count(),1);assert.equal(await page.locator('[data-visited]').count(),17);assert.equal(await page.locator('[data-code-challenge]').count(),3);
  assert.equal(await lab.locator('[data-back]').isDisabled(),true);
  const answer=await page.evaluate(n=>window.POOLabs.simulate(n).answer,i+1);
  await lab.locator('[data-prediction]').fill(String(answer));await lab.locator('[data-check]').click();assert.equal(await lab.locator('[data-feedback]').getAttribute('data-correct'),'true');
  await lab.locator('[data-prediction]').fill('1.5');assert.equal(await lab.locator('[data-feedback]').textContent(),'');assert.equal(await lab.locator('[data-feedback]').getAttribute('data-correct'),null);
  await lab.locator('[data-check]').click();assert.match(await lab.locator('[data-feedback]').textContent(),/inteiro/);assert.equal(await lab.locator('[data-feedback]').getAttribute('data-correct'),null);
  const length=await page.evaluate(n=>window.POOLabs.simulate(n).frames.length,i+1);for(let step=1;step<length;step++)await lab.locator('[data-next]').click();assert.equal(await lab.locator('[data-next]').isDisabled(),true);
  for(const text of await lab.locator('.poo-badge').allTextContents())assert.equal(text,'Em foco nesta etapa');
  const input=lab.locator('[data-controls] input').first();
  if(await input.count()){
   await lab.locator('[data-prediction]').fill(String(answer));await lab.locator('[data-check]').click();
   await input.fill('');assert.equal(await lab.locator('[data-feedback]').textContent(),'');assert.equal(await lab.locator('[data-feedback]').getAttribute('data-correct'),null);assert.equal(await lab.locator('[data-step-count]').textContent(),'—');assert.equal(await lab.locator('[data-next]').isDisabled(),true);
   await lab.locator('[data-check]').click();assert.match(await lab.locator('[data-feedback]').textContent(),/Corrija/);
  }
  await lab.locator('[data-reset]').click();assert.match(await lab.locator('[data-status]').textContent(),/Etapa 1\//);assert.equal(await lab.locator('[data-feedback]').getAttribute('data-correct'),null);
  await lab.locator('[data-expand]').click();assert.equal(await lab.evaluate(e=>e.classList.contains('poo-expanded')),true);await page.keyboard.press('Escape');assert.equal(await lab.evaluate(e=>e.classList.contains('poo-expanded')),false);assert.equal(await lab.locator('[data-expand]').evaluate(e=>document.activeElement===e),true);
  const quiz=page.locator('[data-code-challenge]').first();await quiz.locator('textarea').fill(await quiz.getAttribute('data-expected'));await quiz.locator('[data-check]').click();assert.equal(await quiz.locator('[data-feedback]').getAttribute('data-correct'),'true');await quiz.locator('textarea').fill('outra previsão');assert.equal(await quiz.locator('[data-feedback]').textContent(),'');assert.equal(await quiz.locator('[data-feedback]').getAttribute('data-correct'),null);await quiz.locator('[data-reset]').click();
  if(i===8){await lab.locator('[data-next]').click();await lab.screenshot({path:path.join(artifacts,'poo-polimorfismo.png')});}
 }
 await page.goto(pathToFileURL(path.join(root,'cadernos','02_classes_e_instancias.html')).href);
 await page.keyboard.press('Control+k');await page.locator('#search-input').fill('inversão de dependência');
 const dependency=page.locator('#search-results a[href*="11_inversao_de_dependencia.html"]').first();await dependency.waitFor();await dependency.click();assert.match(page.url(),/11_inversao_de_dependencia/);
 await page.setViewportSize({width:390,height:844});await page.locator('[data-poo-lab]').scrollIntoViewIfNeeded();assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'sem transbordamento na página');await page.screenshot({path:path.join(artifacts,'poo-mobile.png')});await page.locator('#theme-toggle').click();await page.screenshot({path:path.join(artifacts,'poo-dark.png'),animations:'disabled'});
 await page.goto(pathToFileURL(path.join(root,'index.html')).href);await page.keyboard.press('Control+k');await page.locator('#search-input').fill('Singleton');await page.locator('#search-results a[href*="15_singleton.html"]').first().waitFor();
 assert.deepEqual(remote,[]);assert.deepEqual(errors,[]);console.log('OK: 17 cadernos em navegador real; previsão, erro, retorno, reset, rótulos, ampliação e foco; busca entre cadernos por file://; celular e temas; sem erros JS nem requisições externas.');
 await browser.close();
})().catch(async e=>{console.error(e);await browser?.close();process.exitCode=1;});
