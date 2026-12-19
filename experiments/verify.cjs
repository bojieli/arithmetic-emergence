const fs=require('fs'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'study.html'),'utf8');
const data=require('./results.json');
assert.equal(data.graphs.indecomposables.length,54);
assert.equal(data.setspace.observations,65553);
assert.equal(data.degrees.tests,578);
assert.equal(html.match(/<h2\b/g).length,9);
function check(document){
 const el=x=>document.getElementById(x);
 const checks=[];
 checks.push(String(el('count').textContent)==='7',el('desc').textContent.includes('19'));
 el('again').click();checks.push(String(el('count').textContent)==='19');
 el('turns').value=7;el('wheels').value=5;el('wheels').oninput();
 checks.push(el('desc').textContent.includes('67'));
 el('again').click();checks.push(String(el('count').textContent)==='67');
 el('resetlab').click();el('advance').click();checks.push(String(el('count').textContent)==='1');
 checks.push(el('plot').innerHTML.match(/<circle/g).length===16);
 return checks;
}
if(process.argv.includes('--browser')){
 (async()=>{
 const browser=await require('playwright-core').chromium.launch({headless:true,executablePath:process.env.BROWSER_PATH});
 try{const page=await browser.newPage();await page.setContent(html);
 assert((await page.evaluate('('+check.toString()+')(document)')).every(Boolean));
 console.log('Browser checks passed')}finally{await browser.close()}
 })();
}else{
 const els={};
 for (const [,id,attrs] of html.matchAll(/ id="(\w+)"([^>]*)>/g)){
 els[id]={value:attrs.match(/value="(\d+)"/)?.[1],click(){this.onclick()}}}
 const document={getElementById:id=>els[id]};
 require('vm').runInNewContext(html.match(/<script>([\s\S]+?)<\/script>/)[1],{document});
 assert(check(document).every(Boolean));console.log('DOM stub and data checks passed')
}
