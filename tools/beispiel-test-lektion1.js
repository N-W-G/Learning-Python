for (let i=0;i<60 && !(window.monaco && monaco.editor.getEditors().length);i++) await new Promise(r=>setTimeout(r,500));
const eds = monaco.editor.getEditors();
const wait = (n)=>new Promise(r=>setTimeout(r,n));
const check = async (idx, code) => {
  eds[idx].setValue(code);
  const before = document.querySelectorAll('.py-exercise-cell')[idx].querySelector('.py-exercise-result').innerText;
  document.querySelectorAll('.py-exercise-check')[idx].click();
  for (let i=0;i<120;i++){ await wait(500); const t=document.querySelectorAll('.py-exercise-cell')[idx].querySelector('.py-exercise-result').innerText; if (t && t!==before && !/Running|Checking/i.test(t)) return t; }
  return 'TIMEOUT';
};
const r = {};
r.wrong = await check(0, 'print("hello world")');
r.right = await check(0, 'print("Hello, World!")');
r.two = await check(1, 'print("I am learning Python.")\nprint("This is fun!")');
await wait(500);
r.state = JSON.parse(localStorage.getItem('lernpfad:python-path:v1'));
r.nav = document.getElementById('lp-navbar-stats')?.outerHTML.slice(0,300);
r.strip = document.querySelector('.lp-lesson-strip')?.innerText;
r.done = !!document.querySelector('.lp-lesson-done');
r.toasts = [...document.querySelectorAll('.lp-toast')].map(t=>t.innerText);
r.helpbtns = [...document.querySelectorAll('.lp-help-btn')].map(b=>b.innerText+(b.disabled?' [x]':''));
return r;
