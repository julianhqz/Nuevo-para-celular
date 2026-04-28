
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import json

st.set_page_config(
    page_title="Gusanito Saber Pro - Biofísica",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

questions = json.loads((Path(__file__).parent / "questions.json").read_text(encoding="utf-8"))["questions"]

st.title("🐍 Gusanito Saber Pro: Biofísica Básica")
st.caption("Evaluación con 20 preguntas fijas, controles de integridad, penalización por salida de pestaña e inicio del gusanito al primer movimiento.")


st.markdown("""
<style>
.block-container {
    padding-top: 0.6rem !important;
    padding-left: 0.45rem !important;
    padding-right: 0.45rem !important;
    padding-bottom: 0.3rem !important;
    max-width: 100% !important;
}
header[data-testid="stHeader"] {
    height: 0rem;
}
div[data-testid="stToolbar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)


with st.expander("Configuración del intento", expanded=True):
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Preguntas", "20")
    with c2:
        st.metric("Inicio", "Al mover")
    with c3:
        st.metric("Tiempo de respuesta", "90 s")
    with c4:
        student_label = st.text_input("Nombre/código", "")

n_questions = 20
seconds_per_question = 90
step_ms = 235

payload = {
    "questions": questions,
    "nQuestions": n_questions,
    "secondsPerQuestion": seconds_per_question,
    "stepMs": step_ms,
    "studentLabel": student_label
}

html = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body,.wrapper,.card,.game-shell,.option-card,.statement,.stem{
  -webkit-user-select:none;
  -moz-user-select:none;
  -ms-user-select:none;
  user-select:none;
}
body{margin:0;font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;background:linear-gradient(135deg,#0f172a,#111827 50%,#172554);color:#f8fafc}
.integrity-alert{background:rgba(239,68,68,.13);border:1px solid rgba(248,113,113,.45);color:#fecaca;padding:10px 12px;border-radius:16px;margin:10px 0;font-weight:800}
.integrity-ok{background:rgba(34,197,94,.12);border:1px solid rgba(74,222,128,.35);color:#bbf7d0;padding:10px 12px;border-radius:16px;margin:10px 0;font-weight:800}
.wrapper{width:100%;padding:10px;min-height:100vh}
.card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.13);border-radius:22px;padding:14px;box-shadow:0 18px 50px rgba(0,0,0,.25);backdrop-filter:blur(10px)}
.game-shell{display:grid;grid-template-columns:minmax(310px, .98fr) minmax(310px, 1.02fr);gap:12px;align-items:start}
@media(max-width:950px){
  .wrapper{padding:6px}
  .game-shell{grid-template-columns:1fr;gap:8px}
  .game-shell section:nth-child(1){order:1}
  .game-shell section:nth-child(2){order:2}
  .card{padding:10px;border-radius:18px}
}
.hidden{display:none!important}
.hud{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:10px}
@media(max-width:650px){.hud{grid-template-columns:repeat(4,1fr);gap:5px}}
.metric{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.13);border-radius:16px;padding:8px;min-height:58px}
.metric span{display:block;font-size:11px;color:#cbd5e1}.metric b{display:block;font-size:21px;margin-top:2px}
@media(max-width:650px){
  .metric{min-height:48px;padding:5px;border-radius:13px}
  .metric span{font-size:9px}
  .metric b{font-size:15px}
}
.progress-outer{height:12px;background:rgba(255,255,255,.12);border-radius:999px;overflow:hidden;margin-bottom:14px}
.progress-inner{height:100%;width:100%;border-radius:999px;background:linear-gradient(90deg,#22c55e,#facc15,#ef4444);transition:width .18s linear}
.question-title{font-size:15px;color:#a7f3d0;letter-spacing:.02em;margin-bottom:8px;font-weight:800}
.stem{font-size:18px;font-weight:800;line-height:1.28;margin:0 0 10px}
.statement{background:rgba(255,255,255,.07);border-left:4px solid rgba(56,189,248,.8);padding:7px 9px;border-radius:12px;margin:6px 0;color:#e2e8f0;font-size:14px}
.options-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.option-card{background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:9px;font-size:13.5px;color:#e5e7eb}
@media(max-width:650px){
  .question-title{font-size:12px;margin-bottom:5px}
  .stem{font-size:15px;line-height:1.2;margin-bottom:6px}
  .statement{font-size:12px;line-height:1.15;margin:4px 0;padding:5px 7px}
  .options-grid{grid-template-columns:1fr 1fr;gap:5px;margin-top:6px}
  .option-card{font-size:11.5px;line-height:1.15;padding:6px;border-radius:12px}
}
.option-card strong{color:#fbbf24;margin-right:5px}
.canvas-wrap{position:relative;display:flex;justify-content:center;align-items:center}
canvas{width:min(100%,620px);height:auto;max-height:72vh;aspect-ratio:1/1;background:radial-gradient(circle at 35% 25%,#1e293b,#0f172a 60%);border-radius:26px;border:3px solid rgba(255,255,255,.14);box-shadow:inset 0 0 24px rgba(56,189,248,.14),0 22px 60px rgba(0,0,0,.35)}
@media(max-width:650px){
  canvas{width:96vw;max-width:96vw;max-height:54vh;border-radius:18px;border-width:2px}
}
.overlay{position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:18px}
.overlay.show{display:flex}.overlay-box{background:rgba(15,23,42,.9);border:1px solid rgba(255,255,255,.16);padding:24px;border-radius:24px;max-width:520px;box-shadow:0 18px 60px rgba(0,0,0,.38)}
.overlay-box h2{margin:0 0 8px;font-size:28px}.overlay-box p{margin:6px 0;color:#e2e8f0;white-space:pre-line}
.controls{display:grid;grid-template-columns:86px 86px 86px;grid-template-rows:62px 62px 62px;gap:7px;justify-content:center;align-items:center;margin-top:10px;user-select:none}
.ctrl{border:none;border-radius:22px;background:linear-gradient(145deg,#e5e7eb,#cbd5e1);box-shadow:0 7px 0 #94a3b8,0 12px 22px rgba(0,0,0,.24);color:#0f172a;font-size:28px;font-weight:900;cursor:pointer;height:60px;touch-action:manipulation}
@media(max-width:650px){
  .controls{grid-template-columns:74px 74px 74px;grid-template-rows:50px 50px 50px;gap:5px;margin-top:6px}
  .ctrl{height:48px;font-size:24px;border-radius:17px;box-shadow:0 5px 0 #94a3b8,0 8px 16px rgba(0,0,0,.24)}
  .footer-note{font-size:10.5px;margin-top:5px}
  .integrity-alert,.integrity-ok{font-size:11px;padding:6px 8px;margin:5px 0;border-radius:12px}
  .progress-outer{height:8px;margin-bottom:7px}
}
.ctrl:active,.ctrl.active{transform:translateY(5px);box-shadow:0 3px 0 #94a3b8,0 8px 18px rgba(0,0,0,.24);background:linear-gradient(145deg,#bbf7d0,#86efac)}
.up{grid-column:2;grid-row:1}.left{grid-column:1;grid-row:2}.down{grid-column:2;grid-row:3}.right{grid-column:3;grid-row:2}
.primary-btn,.secondary-btn{border:none;border-radius:18px;padding:12px 18px;font-size:16px;font-weight:900;cursor:pointer;margin:6px}
.primary-btn{background:linear-gradient(135deg,#22c55e,#16a34a);color:white;box-shadow:0 12px 28px rgba(34,197,94,.3)}
.secondary-btn{background:rgba(255,255,255,.13);color:white;border:1px solid rgba(255,255,255,.14)}
.notice{color:#fde68a;font-size:14px;margin-top:8px}.footer-note{color:#cbd5e1;font-size:13px;margin-top:10px}
.result-table{width:100%;border-collapse:collapse;margin-top:12px;background:white;color:#111827;border-radius:16px;overflow:hidden}
.result-table th,.result-table td{padding:9px;border-bottom:1px solid #e5e7eb;font-size:13px;text-align:left}.result-table th{background:#e5e7eb}
</style>
</head>
<body>
<div class="wrapper">
  <div id="startScreen" class="card">
    <h2 style="margin-top:0">🐍 Gusanito Saber Pro: Biofísica Básica</h2>
    <p>Lee la pregunta. El gusanito no se moverá hasta que presiones una flecha, W-A-S-D o un botón táctil. Desde que aparece la pregunta, salir de la pestaña anula esa pregunta.</p>
    <p class="notice">Funciona con flechas del computador, W-A-S-D y botones táctiles. Si chocas, te quedas quieto, se acaba el tiempo o comes una opción incorrecta, esa pregunta queda en cero.</p>
    <div class="integrity-alert">Control de integridad activo: desde que aparece la pregunta, si sales de la pestaña, cambias de ventana o la página pierde foco, esa pregunta se anula y queda en cero.</div>
    <button class="secondary-btn" onclick="goFullscreen()">Pantalla completa</button>
    <button class="primary-btn" onclick="startGame()">Iniciar intento</button>
  </div>

  <div id="gameScreen" class="game-shell hidden">
    <section class="card">
      <div class="hud">
        <div class="metric"><span>Pregunta</span><b id="qCounter">1/10</b></div>
        <div class="metric"><span>Tiempo</span><b id="timeLeft">90s</b></div>
        <div class="metric"><span>Puntaje</span><b id="scoreBox">0</b></div>
        <div class="metric"><span>Estado</span><b id="stateBox">Lectura</b></div>
      </div>
      <div class="progress-outer"><div class="progress-inner" id="progressBar"></div></div>
      <div id="integrityBox" class="integrity-ok">Integridad activa: permanece en esta pestaña hasta responder.</div>
      <div class="question-title" id="topicBox"></div>
      <p class="stem" id="stemBox"></p>
      <div id="statementsBox"></div>
      <div class="options-grid" id="optionsBox"></div>
    </section>

    <section class="card">
      <div class="canvas-wrap">
        <canvas id="gameCanvas" width="640" height="640" tabindex="0"></canvas>
        <div id="overlay" class="overlay">
          <div class="overlay-box">
            <h2 id="overlayTitle">Inicio por flecha</h2>
            <p id="overlayText">Tienes Al moveregundos para leer antes de que el gusanito empiece.</p>
            <button id="nextBtn" class="primary-btn hidden" onclick="nextQuestion()">Siguiente pregunta</button>
          </div>
        </div>
      </div>
      <div class="controls">
        <button class="ctrl up" data-dir="UP">▲</button>
        <button class="ctrl left" data-dir="LEFT">◀</button>
        <button class="ctrl down" data-dir="DOWN">▼</button>
        <button class="ctrl right" data-dir="RIGHT">▶</button>
      </div>
      <p class="footer-note">En computador: flechas o W-A-S-D. En celular/tablet: botones táctiles. El gusanito empieza apenas recibe el primer movimiento; antes de eso, salir de la pestaña también anula la pregunta.</p>
      <button class="secondary-btn" style="width:100%;margin-top:4px" onclick="goFullscreen()">Pantalla completa</button>
    </section>
  </div>

  <div id="finalScreen" class="card hidden">
    <h2>Informe final</h2>
    <div id="finalSummary"></div>
    <div id="attemptStatus" class="notice"></div>
    <button id="pdfBtn" class="primary-btn" onclick="downloadReport()">Generar informe PDF y cerrar intento</button>
    <button id="retryBtn" class="secondary-btn" onclick="newAttempt()">Nuevo intento</button>
    <div id="reportTable"></div>
  </div>
</div>

<script>
const CONFIG = __PAYLOAD__;

let selectedQuestions = [], currentIndex = 0, score = 0, answers = [];
let bestGrade = Number(localStorage.getItem("gusanito_best_grade") || "0");
let bestScore = Number(localStorage.getItem("gusanito_best_score") || "0");
let bestMaxScore = Number(localStorage.getItem("gusanito_best_max_score") || "20");
let bestAnswers = JSON.parse(localStorage.getItem("gusanito_best_answers") || "[]");
let lockedAfterReport = localStorage.getItem("gusanito_locked_after_report") === "true";
let integrityEvents = [];
let currentQuestionIntegrityEvents = [];
let integrityPenaltyArmed = false;
let canvas = document.getElementById("gameCanvas");
let ctx = canvas.getContext("2d");
let grid = 18, cell = canvas.width / grid;
let snake = [], direction = "RIGHT", nextDirection = "RIGHT", foods = {};
let lastStep = 0, running = false, reading = true, roundResolved = false;
let activeStart = 0, lastInput = 0, animationId = null;
let waitingFirstMove = true;
const inactivityLimitMs = 7500;

function shuffle(arr){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function escapeHtml(text){return String(text).replace(/[&<>"']/g,m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[m]));}

function goFullscreen(){
  const el = document.documentElement;
  if(el.requestFullscreen){ el.requestFullscreen().catch(()=>{}); }
  else if(el.webkitRequestFullscreen){ el.webkitRequestFullscreen(); }
}

function startGame(){
  if(lockedAfterReport){
    document.getElementById("startScreen").innerHTML = `
      <h2 style="margin-top:0">Intento cerrado</h2>
      <p>El informe ya fue generado. Por seguridad evaluativa, no se permiten nuevos intentos desde este navegador.</p>
      <p class="notice">Calificación final conservada: ${bestGrade.toFixed(2)} / 5.0</p>
    `;
    return;
  }
  selectedQuestions = shuffle(CONFIG.questions).slice(0, CONFIG.nQuestions);
  currentIndex = 0; score = 0; answers = [];
  document.getElementById("startScreen").classList.add("hidden");
  document.getElementById("finalScreen").classList.add("hidden");
  document.getElementById("gameScreen").classList.remove("hidden");
  canvas.focus();
  startRound();
}

function currentQuestion(){return selectedQuestions[currentIndex];}

function startRound(){
  const mid = Math.floor(grid/2);
  snake = [{x:mid,y:mid},{x:mid-1,y:mid},{x:mid-2,y:mid}];
  direction = "RIGHT"; nextDirection = "RIGHT"; foods = {};
  lastStep = 0; running = false; reading = false; waitingFirstMove = true; roundResolved = false;
  currentQuestionIntegrityEvents = [];
  integrityPenaltyArmed = true;
  activeStart = 0;
  lastInput = Date.now();
  placeFoods(); renderQuestion();
  showOverlay("Listo para iniciar", "Lee la pregunta. El gusanito empezará inmediatamente cuando presiones una flecha, W-A-S-D o un botón táctil. Si sales de la pestaña antes de mover, esta pregunta queda en cero.", false);
  document.getElementById("stateBox").innerText = "Esperando";
  if(animationId) cancelAnimationFrame(animationId);
  animationId = requestAnimationFrame(loop);
}

function renderQuestion(){
  const q=currentQuestion();
  document.getElementById("qCounter").innerText = `${currentIndex+1}/${selectedQuestions.length}`;
  document.getElementById("scoreBox").innerText = String(score);
  document.getElementById("topicBox").innerText = `${q.topic} · Dificultad ${q.difficulty}`;
  document.getElementById("stemBox").innerText = q.stem;
  const stBox=document.getElementById("statementsBox"); stBox.innerHTML="";
  (q.statements||[]).forEach((s,i)=>{const div=document.createElement("div");div.className="statement";div.textContent=`${i+1}. ${s}`;stBox.appendChild(div);});
  const opBox=document.getElementById("optionsBox"); opBox.innerHTML="";
  Object.entries(q.options).forEach(([k,v])=>{const div=document.createElement("div");div.className="option-card";div.innerHTML=`<strong>${k}.</strong> ${escapeHtml(v)}`;opBox.appendChild(div);});
}

function randInt(min,max){return Math.floor(Math.random()*(max-min+1))+min;}
function placeFoods(){
  const zones={A:[1,1,Math.floor(grid/2)-1,Math.floor(grid/2)-1],B:[Math.floor(grid/2),1,grid-2,Math.floor(grid/2)-1],C:[1,Math.floor(grid/2),Math.floor(grid/2)-1,grid-2],D:[Math.floor(grid/2),Math.floor(grid/2),grid-2,grid-2]};
  const occupied=new Set(snake.map(p=>`${p.x},${p.y}`));
  ["A","B","C","D"].forEach(label=>{
    for(let i=0;i<200;i++){
      const z=zones[label], x=randInt(z[0],z[2]), y=randInt(z[1],z[3]), key=`${x},${y}`;
      if(!occupied.has(key)){foods[label]={x,y};occupied.add(key);break;}
    }
  });
}

function setDirection(dir){
  const opposite={UP:"DOWN",DOWN:"UP",LEFT:"RIGHT",RIGHT:"LEFT"};
  if(!dir) return;
  if(dir!==opposite[direction]){
    nextDirection=dir;
    lastInput=Date.now();

    if(waitingFirstMove && !roundResolved){
      waitingFirstMove = false;
      running = true;
      reading = false;
      activeStart = Date.now();
      lastStep = performance.now() - CONFIG.stepMs;
      hideOverlay();
      document.getElementById("stateBox").innerText = "Jugando";
    }
  }
}

function loop(timestamp){
  updateHud(); draw();
  if(!roundResolved){
    const now=Date.now();
    if(waitingFirstMove){
      // La pregunta ya está activa para integridad, pero el gusanito y el temporizador
      // no comienzan hasta el primer movimiento del estudiante.
    } else if(running){
      if(now-lastInput>inactivityLimitMs){resolveRound(null,"Pregunta perdida por inactividad: el gusanito dejó de moverse.");}
      else if((now-activeStart)/1000>=CONFIG.secondsPerQuestion){resolveRound(null,"Tiempo agotado antes de comer una opción.");}
      else if(timestamp-lastStep>=CONFIG.stepMs){stepSnake();lastStep=timestamp;}
    }
  }
  animationId=requestAnimationFrame(loop);
}

function updateHud(){
  const now=Date.now();
  if(waitingFirstMove){
    document.getElementById("timeLeft").innerText="Pulsa flecha";
    document.getElementById("progressBar").style.width="100%";
    return;
  }
  const elapsed=Math.floor((now-activeStart)/1000);
  const remaining=Math.max(0,CONFIG.secondsPerQuestion-elapsed);
  document.getElementById("timeLeft").innerText=`${remaining}s`;
  document.getElementById("progressBar").style.width=`${(remaining/CONFIG.secondsPerQuestion)*100}%`;
}

function stepSnake(){
  direction=nextDirection;
  const head=snake[0]; let nx=head.x, ny=head.y;
  if(direction==="UP")ny--; if(direction==="DOWN")ny++; if(direction==="LEFT")nx--; if(direction==="RIGHT")nx++;
  if(nx<0||nx>=grid||ny<0||ny>=grid||snake.some(p=>p.x===nx&&p.y===ny)){resolveRound(null,"Choque con pared o consigo mismo.");return;}
  snake.unshift({x:nx,y:ny});
  let eaten=null; Object.entries(foods).forEach(([label,pos])=>{if(pos.x===nx&&pos.y===ny)eaten=label;});
  if(eaten){const q=currentQuestion(); resolveRound(eaten, eaten===q.correct ? "El gusanito comió la opción correcta." : "El gusanito comió una opción incorrecta.");}
  else snake.pop();
}

function resolveRound(chosen,reason){
  if(roundResolved)return; roundResolved=true; running=false; waitingFirstMove=false; integrityPenaltyArmed=false;
  const q=currentQuestion(); const correct=chosen===q.correct; const points=correct?(q.points||1):0; score+=points;
  answers.push({number:currentIndex+1,topic:q.topic,difficulty:q.difficulty,question:q.stem,statements:q.statements||[],options:q.options,chosen:chosen||"Sin respuesta",correct:q.correct,isCorrect:correct,points,maxPoints:q.points||1,reason,feedback:q.feedback,integrityEvents:[...currentQuestionIntegrityEvents]});
  document.getElementById("scoreBox").innerText=String(score);
  document.getElementById("stateBox").innerText=correct?"Correcta":"Cero";
  showOverlay(correct?"✅ Correcto":"❌ Pregunta en cero", `${reason}\n\nRespuesta correcta: ${q.correct}. ${q.feedback}`, true);
}

function nextQuestion(){if(currentIndex+1>=selectedQuestions.length)finishGame();else{currentIndex++;startRound();}}

function finishGame(){
  if(animationId) cancelAnimationFrame(animationId);
  document.getElementById("gameScreen").classList.add("hidden");
  document.getElementById("finalScreen").classList.remove("hidden");

  const maxScore=answers.reduce((a,b)=>a+b.maxPoints,0);
  const gradeNum=maxScore?((score/maxScore)*5):0;
  const grade=gradeNum.toFixed(2);

  if(gradeNum >= bestGrade){
    bestGrade = gradeNum;
    bestScore = score;
    bestMaxScore = maxScore;
    bestAnswers = JSON.parse(JSON.stringify(answers));
    localStorage.setItem("gusanito_best_grade", String(bestGrade));
    localStorage.setItem("gusanito_best_score", String(bestScore));
    localStorage.setItem("gusanito_best_max_score", String(bestMaxScore));
    localStorage.setItem("gusanito_best_answers", JSON.stringify(bestAnswers));
  }

  document.getElementById("finalSummary").innerHTML=
    `<p><strong>Estudiante:</strong> ${escapeHtml(CONFIG.studentLabel||"Sin nombre registrado")}</p>
     <p><strong>Resultado del intento actual:</strong> ${score} / ${maxScore} · <strong>Nota:</strong> ${grade} / 5.0</p>
     <p><strong>Mejor calificación conservada:</strong> ${bestScore} / ${bestMaxScore} · <strong>${bestGrade.toFixed(2)} / 5.0</strong></p>`;

  document.getElementById("attemptStatus").innerText = lockedAfterReport
    ? "El informe ya fue generado. No se permiten nuevos intentos."
    : "Puedes realizar un nuevo intento. La aplicación conservará únicamente la calificación más alta. Cuando generes el PDF, el intento quedará cerrado.";

  document.getElementById("retryBtn").classList.toggle("hidden", lockedAfterReport);
  document.getElementById("pdfBtn").classList.toggle("hidden", lockedAfterReport);

  let html=`<table class="result-table"><thead><tr><th>Pregunta</th><th>Tema</th><th>Marcada</th><th>Correcta</th><th>Puntos</th><th>Resultado</th><th>Integridad</th></tr></thead><tbody>`;
  bestAnswers.forEach(a=>{
    const integ = (a.integrityEvents && a.integrityEvents.length) ? a.integrityEvents.join("; ") : "Sin eventos";
    html+=`<tr><td>${a.number}</td><td>${escapeHtml(a.topic)}</td><td>${escapeHtml(a.chosen)}</td><td>${a.correct}</td><td>${a.points}/${a.maxPoints}</td><td>${a.isCorrect?"Correcta":"Incorrecta / perdida"}</td><td>${escapeHtml(integ)}</td></tr>`;
  });
  html+=`</tbody></table>`; document.getElementById("reportTable").innerHTML=html;
}

function newAttempt(){
  if(lockedAfterReport){
    alert("El informe ya fue generado. No se permiten nuevos intentos.");
    return;
  }
  document.getElementById("finalScreen").classList.add("hidden");
  document.getElementById("gameScreen").classList.remove("hidden");
  startGame();
}

function showOverlay(title,text,showNext){document.getElementById("overlayTitle").innerText=title;document.getElementById("overlayText").innerText=text;document.getElementById("overlay").classList.add("show");document.getElementById("nextBtn").classList.toggle("hidden",!showNext);}
function hideOverlay(){document.getElementById("overlay").classList.remove("show");}

function draw(){
  ctx.clearRect(0,0,canvas.width,canvas.height);
  drawBackground(); drawFoods(); drawSnake();
}

function drawBackground(){
  ctx.save();
  const grad=ctx.createRadialGradient(210,150,40,320,320,520);
  grad.addColorStop(0,"#1e3a8a"); grad.addColorStop(.45,"#0f172a"); grad.addColorStop(1,"#020617");
  ctx.fillStyle=grad; roundRect(ctx,0,0,canvas.width,canvas.height,28); ctx.fill();
  ctx.globalAlpha=.08; ctx.strokeStyle="#93c5fd"; ctx.lineWidth=1;
  for(let i=1;i<grid;i++){const p=i*cell;ctx.beginPath();ctx.moveTo(p,14);ctx.lineTo(p,canvas.height-14);ctx.stroke();ctx.beginPath();ctx.moveTo(14,p);ctx.lineTo(canvas.width-14,p);ctx.stroke();}
  ctx.restore();
}

function drawFoods(){
  Object.entries(foods).forEach(([label,pos])=>{
    const cx=pos.x*cell+cell/2, cy=pos.y*cell+cell/2;
    ctx.save(); ctx.shadowColor="#fbbf24"; ctx.shadowBlur=18; ctx.fillStyle="#f59e0b";
    ctx.beginPath(); ctx.arc(cx,cy,cell*.38,0,Math.PI*2); ctx.fill();
    ctx.shadowBlur=0; ctx.fillStyle="#111827"; ctx.font="900 24px Arial"; ctx.textAlign="center"; ctx.textBaseline="middle"; ctx.fillText(label,cx,cy+1); ctx.restore();
  });
}

function drawSnake(){
  for(let i=snake.length-1;i>=0;i--){
    const p=snake[i], cx=p.x*cell+cell/2, cy=p.y*cell+cell/2;
    const radius=i===0?cell*.44:cell*(.38-Math.min(i,10)*.006);
    ctx.save(); ctx.shadowColor=i===0?"#86efac":"#22c55e"; ctx.shadowBlur=i===0?14:6;
    const g=ctx.createRadialGradient(cx-5,cy-5,2,cx,cy,radius);
    g.addColorStop(0,i===0?"#bbf7d0":"#86efac"); g.addColorStop(1,i===0?"#16a34a":"#15803d");
    ctx.fillStyle=g; ctx.beginPath(); ctx.arc(cx,cy,radius,0,Math.PI*2); ctx.fill();
    if(i===0)drawSnakeFace(cx,cy);
    ctx.restore();
  }
}

function drawSnakeFace(cx,cy){
  let ex1=cx-8,ey1=cy-7,ex2=cx+8,ey2=cy-7;
  if(direction==="LEFT"){ex1=cx-7;ey1=cy-8;ex2=cx-7;ey2=cy+8;}
  if(direction==="RIGHT"){ex1=cx+7;ey1=cy-8;ex2=cx+7;ey2=cy+8;}
  if(direction==="DOWN"){ex1=cx-8;ey1=cy+7;ex2=cx+8;ey2=cy+7;}
  ctx.fillStyle="#052e16"; ctx.beginPath(); ctx.arc(ex1,ey1,3.2,0,Math.PI*2); ctx.fill(); ctx.beginPath(); ctx.arc(ex2,ey2,3.2,0,Math.PI*2); ctx.fill();
  ctx.strokeStyle="#dcfce7"; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(cx,cy+3,8,.15*Math.PI,.85*Math.PI); ctx.stroke();
}

function roundRect(ctx,x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}

function pdfEscapeText(s){
  return String(s || "").replace(/\\/g,"\\\\").replace(/\(/g,"\\(").replace(/\)/g,"\\)").replace(/\r?\n/g," ");
}

function wrapText(text, maxChars){
  const words = String(text || "").split(/\s+/);
  const lines = [];
  let line = "";
  words.forEach(w => {
    if((line + " " + w).trim().length > maxChars){
      if(line.trim()) lines.push(line.trim());
      line = w;
    } else {
      line = (line + " " + w).trim();
    }
  });
  if(line.trim()) lines.push(line.trim());
  return lines;
}

function makeSimplePDF(lines){
  const pageW = 612, pageH = 792;
  const margin = 48;
  const lineH = 13;
  const maxLines = Math.floor((pageH - margin*2) / lineH);
  const pages = [];
  for(let i=0; i<lines.length; i+=maxLines){
    pages.push(lines.slice(i, i+maxLines));
  }

  let objects = [];
  function addObject(str){ objects.push(str); return objects.length; }

  const fontObj = addObject("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>");
  const pageObjs = [];

  pages.forEach((pageLines) => {
    let content = "BT\n/F1 10 Tf\n";
    let y = pageH - margin;
    pageLines.forEach((line) => {
      const fontSize = line.startsWith("INFORME") ? 14 : (line.startsWith("PREGUNTA") ? 11 : 10);
      content += `/F1 ${fontSize} Tf\n`;
      content += `1 0 0 1 ${margin} ${y} Tm (${pdfEscapeText(line)}) Tj\n`;
      y -= lineH;
    });
    content += "ET";
    const contentObj = addObject(`<< /Length ${content.length} >>\nstream\n${content}\nendstream`);
    const pageObj = addObject(`<< /Type /Page /Parent 0 0 R /MediaBox [0 0 ${pageW} ${pageH}] /Resources << /Font << /F1 ${fontObj} 0 R >> >> /Contents ${contentObj} 0 R >>`);
    pageObjs.push(pageObj);
  });

  const pagesObj = addObject(`<< /Type /Pages /Kids [${pageObjs.map(n=>`${n} 0 R`).join(" ")}] /Count ${pageObjs.length} >>`);

  pageObjs.forEach(objNum => {
    objects[objNum-1] = objects[objNum-1].replace("/Parent 0 0 R", `/Parent ${pagesObj} 0 R`);
  });

  const catalogObj = addObject(`<< /Type /Catalog /Pages ${pagesObj} 0 R >>`);

  let pdf = "%PDF-1.4\n";
  const offsets = [0];
  objects.forEach((obj, i) => {
    offsets.push(pdf.length);
    pdf += `${i+1} 0 obj\n${obj}\nendobj\n`;
  });
  const xrefStart = pdf.length;
  pdf += `xref\n0 ${objects.length+1}\n`;
  pdf += "0000000000 65535 f \n";
  for(let i=1;i<offsets.length;i++){
    pdf += String(offsets[i]).padStart(10,"0") + " 00000 n \n";
  }
  pdf += `trailer\n<< /Size ${objects.length+1} /Root ${catalogObj} 0 R >>\nstartxref\n${xrefStart}\n%%EOF`;
  return pdf;
}

function downloadReport(){
  if(lockedAfterReport){
    alert("El informe ya fue generado. No se permiten nuevos intentos ni nuevas descargas desde esta sesión.");
    return;
  }

  const reportAnswers = bestAnswers && bestAnswers.length ? bestAnswers : answers;
  const maxScore = bestMaxScore || reportAnswers.reduce((a,b)=>a+b.maxPoints,0);
  const reportScore = bestScore || score;
  const grade = bestGrade ? bestGrade.toFixed(2) : (maxScore?((reportScore/maxScore)*5).toFixed(2):"0.00");
  const now = new Date().toLocaleString("es-CO");

  let lines = [];
  lines.push("INFORME DE RESULTADOS - GUSANITO SABER PRO BIOFISICA");
  lines.push("");
  lines.push(`Estudiante: ${CONFIG.studentLabel||"Sin nombre registrado"}`);
  lines.push(`Fecha: ${now}`);
  lines.push("Tipo de reporte: mejor intento registrado antes del cierre");
  lines.push(`Puntaje conservado: ${reportScore} / ${maxScore}`);
  lines.push(`Calificacion conservada: ${grade} / 5.0`);
  lines.push("");
  lines.push("RESUMEN Y RETROALIMENTACION POR PREGUNTA");
  lines.push("");

  reportAnswers.forEach(a=>{
    lines.push(`PREGUNTA ${a.number} - ${a.topic}`);
    lines.push(`Resultado: ${a.isCorrect?"Correcta":"Incorrecta / perdida"}`);
    lines.push(`Respuesta marcada: ${a.chosen}`);
    lines.push(`Respuesta correcta: ${a.correct}`);
    lines.push(`Puntos: ${a.points}/${a.maxPoints}`);
    wrapText(`Motivo: ${a.reason}`, 88).forEach(l=>lines.push(l));
    const integ = (a.integrityEvents && a.integrityEvents.length) ? a.integrityEvents.join("; ") : "Sin eventos de integridad registrados";
    wrapText(`Integridad: ${integ}`, 88).forEach(l=>lines.push(l));
    wrapText(`Retroalimentacion: ${a.feedback}`, 88).forEach(l=>lines.push(l));
    lines.push("");
  });

  const pdf = makeSimplePDF(lines);
  const blob = new Blob([pdf], {type:"application/pdf"});
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "informe_gusanito_biofisica_mejor_intento.pdf";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);

  lockedAfterReport = true;
  localStorage.setItem("gusanito_locked_after_report", "true");
  document.getElementById("attemptStatus").innerText = "Informe generado. El intento quedó cerrado y ya no se permiten nuevos intentos.";
  document.getElementById("retryBtn").classList.add("hidden");
  document.getElementById("pdfBtn").classList.add("hidden");
}


function registerIntegrityEvent(kind){
  const stamp = new Date().toLocaleTimeString("es-CO");
  const msg = `${kind} (${stamp})`;
  integrityEvents.push(msg);
  currentQuestionIntegrityEvents.push(msg);
  const box = document.getElementById("integrityBox");
  if(box){
    box.className = "integrity-alert";
    box.innerText = `Evento de integridad: ${kind}. La pregunta queda anulada.`;
  }
}

function penalizeForLeavingPage(kind){
  if(lockedAfterReport) return;
  if(!integrityPenaltyArmed) return;
  if(roundResolved) return;
  if(document.getElementById("gameScreen").classList.contains("hidden")) return;
  registerIntegrityEvent(kind);
  resolveRound(null, `Pregunta anulada por evento de integridad: ${kind}.`);
}

function blockIntegrityAction(kind){
  if(document.getElementById("gameScreen").classList.contains("hidden")) return;
  registerIntegrityEvent(kind);
}

// Bloqueos básicos de copia/pegado/selección/clic derecho.
// No son seguridad absoluta, pero reducen copia directa desde la página.
document.addEventListener("contextmenu", function(e){
  e.preventDefault();
  blockIntegrityAction("clic derecho bloqueado");
}, {passive:false});

document.addEventListener("copy", function(e){
  e.preventDefault();
  blockIntegrityAction("intento de copiar bloqueado");
}, {passive:false});

document.addEventListener("cut", function(e){
  e.preventDefault();
  blockIntegrityAction("intento de cortar bloqueado");
}, {passive:false});

document.addEventListener("paste", function(e){
  e.preventDefault();
  blockIntegrityAction("intento de pegar bloqueado");
}, {passive:false});

document.addEventListener("selectstart", function(e){
  if(!document.getElementById("gameScreen").classList.contains("hidden")){
    e.preventDefault();
  }
}, {passive:false});

document.addEventListener("dragstart", function(e){
  e.preventDefault();
}, {passive:false});

document.addEventListener("keydown", function(e){
  const key = String(e.key || "").toLowerCase();
  const blockedCtrl = e.ctrlKey || e.metaKey;
  const blocked = blockedCtrl && ["c","v","x","a","s","p","u","i","j"].includes(key);
  const printScreen = key === "printscreen";
  if(blocked || printScreen){
    e.preventDefault();
    blockIntegrityAction(printScreen ? "tecla Print Screen detectada/bloqueada" : `atajo ${e.ctrlKey ? "Ctrl" : "Cmd"}+${String(e.key).toUpperCase()} bloqueado`);
  }
}, {passive:false});

// Penalización por salida de pestaña, cambio de ventana, minimización o pérdida de foco.
document.addEventListener("visibilitychange", function(){
  if(document.hidden){
    penalizeForLeavingPage("salida de la pestaña o cambio de ventana");
  }
});

window.addEventListener("blur", function(){
  // Pequeño margen para evitar algunos falsos positivos al tocar controles embebidos.
  setTimeout(() => {
    if(document.hidden || !document.hasFocus()){
      penalizeForLeavingPage("pérdida de foco de la página");
    }
  }, 120);
});

window.addEventListener("pagehide", function(){
  penalizeForLeavingPage("salida/cierre de la página");
});


// Teclado: flechas y W-A-S-D. Evita scroll con flechas.
window.addEventListener("keydown", function(e){
  const k=e.key;
  const map={ArrowUp:"UP",ArrowDown:"DOWN",ArrowLeft:"LEFT",ArrowRight:"RIGHT",w:"UP",W:"UP",s:"DOWN",S:"DOWN",a:"LEFT",A:"LEFT",d:"RIGHT",D:"RIGHT"};
  if(map[k]){
    e.preventDefault();
    setDirection(map[k]);
    flashButton(map[k]);
  }
}, {passive:false});

// Botones táctiles: pointerdown responde más rápido que click.
document.querySelectorAll(".ctrl").forEach(btn=>{
  const dir=btn.dataset.dir;
  const activate=(e)=>{e.preventDefault();setDirection(dir);btn.classList.add("active");setTimeout(()=>btn.classList.remove("active"),110);canvas.focus();};
  btn.addEventListener("pointerdown",activate,{passive:false});
  btn.addEventListener("click",activate,{passive:false});
});

function flashButton(dir){
  const btn=document.querySelector(`.ctrl[data-dir="${dir}"]`);
  if(btn){btn.classList.add("active");setTimeout(()=>btn.classList.remove("active"),110);}
}

if(lockedAfterReport){
  document.getElementById("startScreen").innerHTML = `
    <h2 style="margin-top:0">Intento cerrado</h2>
    <p>El informe ya fue generado. Por seguridad evaluativa, no se permiten nuevos intentos desde este navegador.</p>
    <p class="notice">Calificación final conservada: ${bestGrade.toFixed(2)} / 5.0</p>
  `;
}
</script>
</body>
</html>
"""

html = html.replace("__PAYLOAD__", json.dumps(payload, ensure_ascii=False))
components.html(html, height=1550, scrolling=True)
