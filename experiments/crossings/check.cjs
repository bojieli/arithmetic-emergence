const assert=require('assert'),simulate=require('./demo.js'),data=require('./data.json');
let count=0;
for(let n=0;n<=10;n++)for(let i=0;i<2**n;i++){
 const w=Array.from({length:n},(_,j)=>i&(1<<j)?'A':'B').join('');
 const f=simulate(w).at(-1);
 assert.equal(f.sum.length,n);
 assert.equal(f.product.length,[...w].reduce((v,x,j)=>v+(x==='A'?w.slice(j).split('B').length-1:0),0));
 assert(f.left&&f.right&&/^\.+$/.test(f.s));count++;
}
assert.deepEqual(simulate('AAABBBB').slice(1).map(f=>f.s),data.trace_3_4.map(row=>row[0]));
for(const c of data.capacity){const fs=simulate('A'.repeat(c.size)+'B'.repeat(c.size));assert.equal(fs.length-1,c.rounds);assert.equal(fs.at(-1).product.length,c.full)}
console.log('Verified',count,'strings and Python cross-checks')
