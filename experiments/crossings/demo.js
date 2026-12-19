function simulate(word){
  let s='a'+word+'b', sum='', product='', left=false, right=false;
  const history=[];
  function snapshot(hits){history.push({s,sum,product,hits,left,right})}
  snapshot([]);
  while(!(left&&right)){
    const next=[...s], hits=[];
    let last=-2;
    for(let p=0;p<=s.length;p++){
      if(p===last+1)continue;
      const x=s[p-1]||'#', y=s[p]||'#';
      if(x==='#'&&'Bb'.includes(y)){
        next[p]='.'; if(y==='B')sum+='|';else left=true;
      }else if(y==='#'&&'Aa'.includes(x)){
        next[p-1]='.'; if(x==='A')sum+='|';else right=true;
      }else if(('Aa'.includes(x)&&'Bb.'.includes(y))||(x==='.'&&'Bb'.includes(y))){
        next[p-1]=y;next[p]=x;
        if(x+y==='AB'){hits.push(p);product+='|'}
      }else continue;
      last=p;
    }
    if(next.join('')===s)throw Error('no move');
    s=next.join('');snapshot(hits)
  }
  return history
}
if(typeof module!=='undefined')module.exports=simulate;
else{
const $=id=>document.getElementById(id);
let frames;
function start(){
  const w=$('word').value.toUpperCase().replace(/[^AB.]/g,'').slice(0,32);
  $('word').value=w;
  frames=simulate(w);
  $('step').max=frames.length-1;$('step').value=0;draw()
}
function draw(){
  let k=+$('step').value, f=frames[k];
  $('index').textContent=k+' / '+(frames.length-1);
  $('status').textContent=f.left&&f.right?'两端已收到结束符，通道静止':'运行中';
  $('line').innerHTML=[...f.s].map((x,i)=>'<span class="'+x+'">'+({A:'A→',B:'←B',a:'▷',b:'◁','.':'·'})[x]+'</span>').join('');
  $('counts').textContent='离场 '+f.sum.length+'　相遇 '+f.product.length;
  $('out').textContent=f.product.replace(/(.{32})/g,'$1\n')||'∅';
  $('map').innerHTML=frames.slice(0,k+1).map(r=>'<div>'+[...r.s].map((v,i)=>'<i class="'+v+'">'+(r.hits.includes(i)?'✦':v==='.'?'·':v)+'</i>').join('')+'</div>').join('');
}
$('step').oninput=draw;$('run').onclick=start;
$('next').onclick=()=>{$('step').value=+$('step').value+1;draw()};
$('end').onclick=()=>{$('step').value=$('step').max;draw()};
$('alt').onclick=()=>{$('word').value='ABABABABAB';start()};
$('base').onclick=()=>{$('word').value='AAAAABBBBB';start()};
start();$('end').click()
}
