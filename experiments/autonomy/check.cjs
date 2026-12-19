const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync('article.html','utf8').split('<script>').find(x=>x.includes('function tick(x,y)')).split('</script>')[0];
const nodes={},ctx={document:{getElementById:id=>nodes[id]??={}}};vm.createContext(ctx);vm.runInContext(src,ctx);
const p=[0,1,1,0];
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  nodes.x.value=''+i;nodes.y.value=''+j;nodes.x.onchange();
  const expected=[p[i],p[i]^p[j],p[i]*p[j]];
  function get(){return [...nodes.ticks.innerHTML.matchAll(/Upper reads (\d)/g)].map(x=>+x[1])}
  assert.deepEqual(get(),expected);nodes.swap.onclick();assert.deepEqual(get(),expected);assert.equal(+nodes.x.value,3-i)
}
console.log('PASS 16 configurations and 16 swaps in a simulated DOM');
