async function refresh(){
 const res=await fetch('/api/slots'); const slots=await res.json();
 const free=slots.filter(s=>!s.occupied).length;
 document.querySelector('#available').textContent=free;
 document.querySelector('#occupied').textContent=slots.length-free;
 document.querySelector('#total').textContent=slots.length;
 document.querySelector('#slots').innerHTML=slots.map(s=>`<button class="slot ${s.occupied?'busy':'free'}" data-id="${s.slot_id}">
 <b>Slot ${s.slot_id}</b><span>${s.occupied?'Occupied':'Available'}</span><small>Updated ${new Date(s.updated_at).toLocaleTimeString()}</small></button>`).join('');
 document.querySelectorAll('.slot').forEach(el=>el.addEventListener('click',async()=>{
   const id=Number(el.dataset.id), occupied=el.classList.contains('free');
   await fetch('/api/sensor',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({slot_id:id,occupied})}); refresh();
 }));
}
document.querySelector('#simulate').addEventListener('click',async()=>{await fetch('/api/simulate',{method:'POST'});refresh();});
refresh(); setInterval(refresh,5000);
