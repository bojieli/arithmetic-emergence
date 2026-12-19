const vm=require('vm'),fs=require('fs')
let els={radial:{value:'1'},threshold:{value:'10'},zoom:{checked:false},chart:{},values:{}},render
const doc={getElementById:k=>els[k],addEventListener:(_,fn)=>render=fn}
vm.runInNewContext(fs.readFileSync('directions.html','utf8').split('<script>')[1].split('</script>')[0],{document:doc})
if(!els.values.innerHTML.includes('0.740383'))throw Error('value')
for(let r of ['1','2'])for(let q of ['10','50','90'])for(let z of [false,true]){
 els.radial.value=r;els.threshold.value=q;els.zoom.checked=z;render()
 let s=els.chart.innerHTML
 if(/NaN|undefined/.test(s)||s.split('<circle').length-1!==(z?21:28))throw Error('chart')
 for(let v of s.matchAll(/cy="([.0-9-]+)"/g))if(+v[1]<38||+v[1]>330)throw Error(v[1])
}
console.log('12 states passed')
