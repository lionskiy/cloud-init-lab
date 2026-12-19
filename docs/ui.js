const $=s=>document.querySelector(s)
const calc=$('.calc')
if(calc){
 function sum(){
   const inputs=[...calc.querySelectorAll('input')]
   if(inputs.some(el=>!el.validity.valid || el.value==='')){calc.querySelector('output').textContent='Укажите обе суммы в рублях';return}
   const [rent,ip]=inputs.map(el=>el.valueAsNumber)
   const extra=calc.querySelector('select')?.value==='pro'?' + $20':''
   calc.querySelector('output').textContent=(rent+ip).toLocaleString('ru-RU')+' ₽'+extra+' в месяц'
 }
 calc.addEventListener('input',sum);sum()
}
document.querySelectorAll('pre').forEach(pre=>{
 const b=document.createElement('button')
 b.textContent='Скопировать'
 b.onclick=async()=>{
  const text=pre.querySelector('code')
  try{await navigator.clipboard.writeText(text.textContent);b.textContent='Скопировано ✓'}
  catch{const r=document.createRange();r.selectNodeContents(text);const s=window.getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Нажмите Ctrl+C или ⌘C'}
  setTimeout(()=>b.textContent='Скопировать',2800)
 }
 pre.prepend(b)
})
const ip=$('#addr')
if(ip){
 const commands=[...document.querySelectorAll('code[data-ip]')].map(e=>[e,e.textContent])
 ip.oninput=()=>{
  const val=ip.value.trim(),parts=val.split('.')
  const ok=parts.length===4 && parts.every(n=>/^(0|[1-9]\d{0,2})$/.test(n)&&+n<256)
  for(const [el,template] of commands)el.textContent=template.replaceAll('АДРЕС_СЕРВЕРА',ok?val:'АДРЕС_СЕРВЕРА')
  $('#check').textContent=ok?'Адрес подставлен в команды ниже.':'Введите четыре числа через точку. Пароль здесь не нужен.'
 }
}
