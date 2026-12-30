const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const root=process.env.POO_ROOT||path.resolve(__dirname,'..'),dir=process.env.POO_TEST_ARTIFACTS||require('node:os').tmpdir();let browser;
(async()=>{
 fs.mkdirSync(dir,{recursive:true});browser=await chromium.launch({executablePath:process.env.POO_BROWSER_PATH||(process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe':undefined),headless:true});
 const page=await browser.newPage({viewport:{width:1500,height:1000}}),errors=[],remote=[];page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url());});
 for(const [topic,slug]of [[2,'02_classes_e_instancias'],[3,'03_metodos_e_self']]){
  await page.goto(pathToFileURL(path.join(root,'cadernos',slug+'.html')).href);const lab=page.locator('[data-poo-lab]'),progress=lab.locator('[data-trace-progress]');
  assert.equal(await lab.locator('[data-expand]').count(),1);assert.equal(await lab.locator('svg').count(),1);assert.equal(await lab.locator('.trace-line.active').count(),1);assert.equal(await lab.locator('[data-operation]').isVisible(),false);
  await progress.focus();await page.keyboard.press('ArrowRight');assert.equal(await progress.inputValue(),'2');await lab.locator('[data-reset]').click();
  const modes=await page.evaluate(n=>window.POOLabs.config[n].modes.map(x=>x[0]),topic);
  for(const mode of modes){
   await lab.locator('select').selectOption(mode);assert.match(await lab.locator('[data-status]').textContent(),/Etapa 1\//);assert.match(await lab.locator('.trace-results').textContent(),/Sem saída/);
   const length=await page.evaluate(({topic,mode})=>window.POOLabs.simulate(topic,{mode}).frames.length,{topic,mode});
   await progress.fill(String(length-2));assert.match(await lab.locator('[data-step-count]').textContent(),new RegExp('^'+(length-2)+' de '));
   await lab.locator('[data-next]').click();assert.equal(await progress.inputValue(),String(length-1));
   await lab.locator('[data-trace-finish]').click();assert.equal(await progress.inputValue(),String(length));assert.equal(await lab.locator('[data-next]').isDisabled(),true);assert.equal(await lab.locator('[data-trace-finish]').isDisabled(),true);
   const expected=await page.evaluate(({topic,mode})=>window.POOLabs.simulate(topic,{mode}).frames.at(-1).scene.stdout[0],{topic,mode});assert.ok((await lab.locator('.trace-results').textContent()).includes(expected));
   await lab.locator('[data-back]').click();assert.match(await lab.locator('.trace-results').textContent(),/Sem saída/);
  }
  await lab.locator('[data-reset]').click();await lab.locator('[data-controls] input').first().fill('');assert.equal(await progress.isDisabled(),true);assert.equal(await lab.locator('[data-trace-finish]').isDisabled(),true);assert.equal(await lab.locator('svg').count(),0);
  await lab.locator('[data-reset]').click();await lab.locator('[data-expand]').click();assert.equal(await lab.locator('[data-trace-setup]').getAttribute('open'),null);
  await page.keyboard.press('Shift+Tab');assert.equal(await lab.locator('details').last().locator('summary').evaluate(e=>document.activeElement===e),true);await page.keyboard.press('Tab');assert.equal(await lab.locator('[data-expand]').evaluate(e=>document.activeElement===e),true);
  const callStep=await page.evaluate(n=>window.POOLabs.simulate(n).frames.findIndex(f=>f.kind==='write')+1,topic);await progress.fill(String(callStep));
  await lab.screenshot({path:path.join(dir,`poo-${topic}-expanded.png`),animations:'disabled'});
  await page.keyboard.press('Escape');assert.equal(await lab.locator('[data-expand]').evaluate(e=>document.activeElement===e),true);assert.notEqual(await lab.locator('[data-trace-setup]').getAttribute('open'),null);
  await page.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:()=>Promise.reject(new Error('Clipboard indisponível no teste offline'))}}));
  await lab.getByRole('button',{name:'Copiar programa completo'}).click();assert.equal(await lab.locator('.trace-copy-source').inputValue(),await page.evaluate(n=>window.POOLabs.simulate(n).program.join('\n')+'\n',topic));
  await page.setViewportSize({width:390,height:844});await lab.scrollIntoViewIfNeeded();assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
  await lab.locator('[data-trace-finish]').click();await lab.screenshot({path:path.join(dir,`poo-${topic}-mobile.png`),animations:'disabled'});
  await page.locator('#theme-toggle').click();await lab.screenshot({path:path.join(dir,`poo-${topic}-dark.png`),animations:'disabled'});
  await lab.locator('[data-expand]').click();assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));await page.keyboard.press('Escape');
  await page.setViewportSize({width:1500,height:1000});
 }
 assert.deepEqual(errors,[]);assert.deepEqual(remote,[]);await browser.close();console.log('OK: oito cenários, SVG, código ativo, navegação, faixa de etapas, erros, ampliação única, celular, temas e offline.');
})().catch(async e=>{console.error(e);await browser?.close();process.exitCode=1;});
