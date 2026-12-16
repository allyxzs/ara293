"""Página web: vinho e âmbar acolhedor, jornada da pessoa nova."""

PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 293 · Hospitalidade &amp; Acolhida</title>
<style>
:root{--bg:#170a10;--card:rgba(232,163,61,.07);--linha:rgba(232,163,61,.25);--txt:#fdf3e7;--mut:#d9b48f;--vinho:#8e2440;--ambar:#e8a33d}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(900px 520px at 10% -10%,rgba(142,36,64,.5),transparent),radial-gradient(700px 420px at 95% 0,rgba(232,163,61,.22),transparent),var(--bg);color:var(--txt);font-family:Georgia,serif;padding:30px}
header{display:flex;justify-content:space-between;flex-wrap:wrap;gap:14px;align-items:center}
h1{font-size:36px;margin:0;font-weight:600}h1 span{background:linear-gradient(90deg,#e2607f,var(--ambar));-webkit-background-clip:text;background-clip:text;color:transparent}
.pilulas b{border:1px solid var(--linha);border-radius:999px;padding:7px 15px;font-size:13px;color:var(--mut);font-family:system-ui}.pilulas b.on{background:linear-gradient(90deg,var(--vinho),var(--ambar));color:#fff;border:0}
.jornada{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:28px 0}
.etapa{background:var(--card);border:1px solid var(--linha);border-radius:20px;padding:18px;backdrop-filter:blur(8px)}
.etapa small{color:var(--ambar);text-transform:uppercase;letter-spacing:.12em;font-family:system-ui;font-size:11px}
.etapa p{margin:8px 0 0;line-height:1.45}
.grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.cartao{background:var(--card);border:1px solid var(--linha);border-radius:22px;padding:20px;backdrop-filter:blur(8px)}
.numero{font-size:54px;font-weight:700;color:var(--ambar);line-height:1}
.rotulo{color:var(--mut);font-size:12px;text-transform:uppercase;letter-spacing:.1em;font-family:system-ui}
.anfitriao{border-left:4px solid var(--vinho);padding:8px 0 8px 14px;margin:12px 0}
.anfitriao b{font-size:18px}.chip{display:inline-block;background:rgba(232,163,61,.16);border-radius:999px;padding:3px 10px;margin:3px 3px 0 0;font-size:13px;font-family:system-ui}
li{margin:7px 0;line-height:1.45}footer{color:var(--mut);margin-top:26px;font-size:13px;font-family:system-ui}
</style></head><body>
<header><h1>ARA 293 · <span>Hospitalidade &amp; Acolhida</span></h1>
<nav class="pilulas"><b class="on">Jornada</b><b>Anfitriões</b><b>Pareamentos</b></nav></header>
<p id="sub" style="color:var(--mut)"></p>
<section class="jornada" id="jornada"></section>
<section class="grade">
 <article class="cartao"><div class="rotulo">Pessoas novas acolhidas</div><div class="numero" id="acolhidos">–</div><p id="cobertura"></p></article>
 <article class="cartao"><div class="rotulo">Afinidade média</div><div class="numero" id="afinidade">–</div><p>interesses e idioma em comum com o anfitrião</p></article>
 <article class="cartao"><div class="rotulo">Capacidade usada</div><div class="numero" id="capacidade">–</div><p id="capacidadeDetalhe"></p></article>
</section>
<section class="grade" style="margin-top:16px">
 <article class="cartao"><h2>Anfitriões da casa</h2><div id="anfitrioes"></div></article>
 <article class="cartao"><h2>Quem recebe quem</h2><ul id="pareamentos"></ul><h2>Alertas</h2><ul id="alertas"></ul></article>
</section>
<footer>Local e privado: roda só em 127.0.0.1:2930, sem rede externa. Contatos e tokens sempre mascarados.</footer>
<script>
fetch('/api/demo').then(r=>r.json()).then(a=>{
 document.getElementById('sub').textContent=a.evento;
 document.getElementById('jornada').innerHTML=a.jornada.map((j,i)=>'<article class="etapa"><small>'+(i+1)+' · '+j.etapa+'</small><p>'+j.tarefa+'</p></article>').join('');
 document.getElementById('acolhidos').textContent=a.acolhidos+'/'+a.novatos;
 document.getElementById('cobertura').textContent=a.cobertura+'% de cobertura de acolhida';
 document.getElementById('afinidade').textContent=a.afinidadeMedia;
 document.getElementById('capacidade').textContent=a.capacidadeUsada+'%';
 document.getElementById('capacidadeDetalhe').textContent=a.acolhidos+' de '+a.capacidadeTotal+' vagas de anfitrião';
 document.getElementById('anfitrioes').innerHTML=a.anfitrioes.map(h=>'<div class="anfitriao"><b>'+h.nome+'</b> <span style="color:var(--mut)">'+h.carga+'/'+h.capacidade+' pessoas novas</span><br>'+h.novatos.map(n=>'<span class="chip">'+n+'</span>').join('')+'</div>').join('');
 document.getElementById('pareamentos').innerHTML=a.pareamentos.map(p=>'<li><b>'+p.novato+'</b> → '+p.anfitriao+' <span style="color:var(--mut)">(afinidade '+p.afinidade+(p.interessesComuns.length?'; '+p.interessesComuns.join(', '):'')+')</span></li>').join('');
 document.getElementById('alertas').innerHTML=(a.alertas.length?a.alertas:['Nenhum alerta: todo mundo acolhido.']).map(x=>'<li>'+x+'</li>').join('');
});
</script></body></html>"""
