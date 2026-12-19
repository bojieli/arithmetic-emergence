const vm=require('vm'),fs=require('fs'),assert=require('assert');
const els={};for(let id of ['one','two','mode','mod','again','restore','stat','case'])els[id]={value:1};
els.mod.value=7;
const doc={getElementById:i=>els[i]};
vm.runInNewContext(fs.readFileSync('lab.html','utf8').split('<script>')[1].split('</script>')[0],{document:doc});
let pairs=0;
for(const q of [7,15,30,60,120])for(const s of [0,1,2,3]){
 els.mod.value=q;els.mode.value=s;els.mod.oninput();
 let hits=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){
  els.one.value=a;els.two.value=b;els.one.oninput();
  const y=Number(els.stat.textContent.split(' ')[1]);hits+=y===a*b%q;
  els.again.onclick();assert.equal(Number(els.one.value),y);pairs++;
 }
 assert(els.case.textContent.includes((100*hits/q/q).toFixed(2)+'%'));
}
console.log(pairs,'input pairs and reuse actions checked');
