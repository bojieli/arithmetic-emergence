const fs=require('fs'),vm=require('vm')
let html=fs.readFileSync('signals.html','utf8')
let elements={},run
const ctx={document:{getElementById:id=>elements[id]??={checked:true,value:295},addEventListener:(k,fn)=>run=fn}}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],ctx)
for(let i=0;i<=520;i+=10){
 elements.time.value=i;run()
 if(!elements.graph.innerHTML.includes('path')||elements.graph.innerHTML.match(/NaN|undefined|Infinity/))throw Error(i)
}
console.log('OK',elements.now.textContent,elements.rows.innerHTML.length)
