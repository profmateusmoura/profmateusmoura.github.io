const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const root=process.env.AOC_ROOT||__dirname,artifacts=process.env.AOC_TEST_ARTIFACTS||fs.mkdtempSync(path.join(require('node:os').tmpdir(),'aoc-alu-'));
fs.mkdirSync(artifacts,{recursive:true});let browser;
(async()=>{
 browser=await chromium.launch({executablePath:process.env.AOC_BROWSER_PATH||(process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe':undefined),headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[],requests=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});
 await page.goto(pathToFileURL(path.join(root,'modulos/modulo-05.html')).href);
 const lab=page.locator('#ext-lab-ula'),word=lab.locator('[data-result-word]'),next=lab.locator('[data-next]'),range=lab.locator('[data-alu-progress]');
 const stage=()=>lab.getAttribute('data-alu-stage'),partial=()=>lab.locator('[data-partial-word]').textContent();
 async function preset(name){await lab.locator('[name=example]').selectOption(name);assert.equal(await stage(),'setup');assert.equal(await word.textContent(),'?'.repeat(Number(await lab.locator('[name=width]').inputValue())));}
 async function finish(){await lab.locator('[data-finish]').click();assert.equal(await stage(),'output');assert.equal(await next.isDisabled(),true);}
 async function setting(name,value){await lab.locator('.alu-settings').evaluate(e=>e.open=true);const field=lab.locator(`[name=${name}]`);if(await field.evaluate(e=>e.tagName)==='SELECT')await field.selectOption(String(value));else{await field.fill(String(value));await field.blur();}}
 assert.equal(await lab.locator('[name=width]').inputValue(),'8');assert.equal(await word.textContent(),'????????');assert.equal(await lab.locator('.aoc-expand-button').count(),1);
 await next.click();assert.equal(await stage(),'prepare');assert.match(await lab.locator('[data-control-path]').textContent(),/01111111 \+ 00000000 \+ 1/);
 for(let bit=0;bit<8;bit++){await next.click();assert.equal(await lab.locator('[data-state=active]').getAttribute('data-cell-bit'),String(bit));assert.equal((await partial()).split('?').length-1,7-bit);}
 assert.equal(await partial(),'10000000');assert.equal(await word.textContent(),'????????');
 await next.click();assert.equal(await stage(),'flags');assert.equal(await lab.locator('[data-overflow-value]').getAttribute('data-overflow-value'),'1');
 await next.click();assert.equal(await stage(),'raw');assert.equal(await lab.locator('[data-raw-less]').getAttribute('data-raw-less'),'1');assert.equal(await lab.locator('[data-reference-less]').getAttribute('data-reference-less'),'0');
 await next.click();assert.match(await lab.locator('[data-corrected-less]').textContent(),/1 XOR 1 = 0/);
 await lab.screenshot({path:path.join(artifacts,'ula-8-slt-correction.png')});
 await next.click();assert.equal(await stage(),'less');assert.equal(await lab.locator('.alu-feedback').count(),1);assert.equal(await lab.locator('[data-cell-bit="0"] .alu-cell-answer').textContent(),'0');
 await next.click();assert.equal(await word.textContent(),'00000000');const finalIndex=await lab.getAttribute('data-alu-step');
 await lab.locator('[name=slt]').selectOption('raw');assert.equal(await lab.getAttribute('data-alu-step'),finalIndex);assert.equal(await word.textContent(),'00000001');assert.equal(await lab.locator('.alu-verdict.is-wrong').count(),1);
 await lab.locator('[name=slt]').selectOption('corrected');assert.equal(await word.textContent(),'00000000');
 await lab.locator('[data-prev]').click();assert.equal(await stage(),'less');assert.equal(await word.textContent(),'????????');
 await range.press('Home');assert.equal(await stage(),'setup');await range.press('End');assert.equal(await word.textContent(),'00000000');
 await preset('slt-negative');await finish();assert.equal(await word.textContent(),'00000001');assert.match(await lab.locator('[data-corrected-less]').textContent(),/0 XOR 1 = 1/);
 await preset('carry');for(let bit=0;bit<10;bit++)await next.click();assert.equal(await stage(),'flags');assert.match(await lab.locator('[data-stage-description]').textContent(),/C7 = 1.*C8 = 1.*Overflow = 1 XOR 1 = 0/);await finish();assert.equal(await word.textContent(),'00000000');assert.match(await lab.locator('.alu-result-flags').textContent(),/Cout = 1.*Overflow = 0/);
 await preset('overflow');await finish();assert.equal(await word.textContent(),'10000000');assert.match(await lab.locator('.alu-result-flags').textContent(),/Cout = 0.*Overflow = 1/);
 await preset('subtract');await finish();assert.equal(await word.textContent(),'00000010');
 for(const [name,expected]of[['and','00001010'],['or','10101111']]){await preset(name);await next.click();assert.match(await lab.locator('[data-stage-description]').textContent(),/não espera o carry/);await finish();assert.equal(await word.textContent(),expected);assert.equal(await lab.locator('.alu-carry').count(),0);assert.equal(await lab.locator('[data-slt-control]').isVisible(),false);}
 await preset('slt-positive');const bit7=lab.locator('[data-operand=a][data-operand-bit="7"]');await bit7.click();assert.equal(await lab.locator('[name=a]').inputValue(),'255');assert.equal(await bit7.evaluate(e=>document.activeElement===e),true);
 await setting('a',256);assert.equal(await lab.locator('[data-alu-error]').isVisible(),true);assert.equal(await next.isDisabled(),true);assert.equal(await lab.locator('[data-output]').isVisible(),false);await setting('a',127);assert.equal(await stage(),'setup');assert.equal(await lab.locator('[data-alu-error]').isVisible(),false);
 await setting('width',4);assert.equal(await lab.locator('[data-alu-svg] [data-cell-bit]').count(),4);assert.equal(await lab.locator('[data-alu-notice]').isVisible(),true);await finish();assert.equal(await word.textContent(),'0000');
 await setting('width',1);await finish();assert.equal(await word.textContent(),'0');
 await preset('slt-positive');await lab.locator('.alu-settings').evaluate(e=>e.open=false);
 await lab.locator('.aoc-expand-button').click();await page.waitForFunction(()=>document.fullscreenElement||document.querySelector('.aoc-expanded'));assert.equal(await lab.locator('.aoc-expand-button').getAttribute('aria-expanded'),'true');
 await range.press('End');assert.equal(await word.textContent(),'00000000');await page.screenshot({path:path.join(artifacts,'ula-8-fullscreen.png')});await lab.locator('.aoc-expand-button').click();await page.waitForFunction(()=>!document.fullscreenElement&&!document.querySelector('.aoc-expanded'));
 await page.setViewportSize({width:390,height:844});await preset('slt-negative');for(let i=0;i<9;i++)await next.click();await page.evaluate(()=>new Promise(requestAnimationFrame));
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),'sem transbordamento móvel');
 const focused=await lab.locator('[data-state=active]').boundingBox(),wrapper=await lab.locator('.alu-diagram-scroll').boundingBox();assert.ok(focused.x>=wrapper.x-2&&focused.x+focused.width<=wrapper.x+wrapper.width+2,'bit ativo permanece visível na área rolável');
 await lab.locator('.alu-stage').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(artifacts,'ula-8-mobile.png')});await page.locator('#theme-toggle').click();await page.screenshot({path:path.join(artifacts,'ula-8-dark.png')});
 assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);console.log('OK: oito exemplos; etapas, carries, overflow, SLT nos dois sentidos, modo bruto/corrigido, entradas negativas, bits clicáveis, validação, 1/4/8 bits, tela inteira única, móvel, temas e funcionamento offline.');
 await browser.close();
})().catch(async e=>{console.error(e);await browser?.close();process.exitCode=1;});
