"use strict";

function calcular(v){
  const m=/^(\d{4})-(\d{2})$/.exec(v.competencia||"");
  if(!m) return {erro:"Competência no formato AAAA-MM."};
  const ano=+m[1], mes=+m[2];
  if(mes<1||mes>12) return {erro:"Mês fora de 1 a 12."};
  if(ano<2026||(ano===2026&&mes<12))
    return {titulo:"Fora do recorte",linhas:["Valor não publicado nesta API. Nada inventado."],selo:"null declarado"};
  const mensal=(ano===2026)?1621:1743;
  const divisor=(v.dataref>="2027-12-16")?200:210;
  const extra={comercio:1,servicos:5,ambos:6}[v.atividade]||5;
  const fmt=n=>"R$ "+n.toFixed(2).replace(".",",");
  return {titulo:"Competência "+v.competencia, selo:"Decreto nº 13.219/2026",
    linhas:["Mensal: "+fmt(mensal),"Diário: "+fmt(mensal/30),
    "Hora com divisor "+divisor+": "+fmt(mensal/divisor),
    "DAS do MEI nesta atividade: "+fmt(mensal*0.05+extra),
    "Competência manda, não a data do pagamento."]};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.setAttribute("role", "alert");
    p.textContent = r.erro + " Corrija a competência para AAAA-MM e calcule de novo; nada foi enviado.";
    caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  mostrar(calcular({
    competencia: document.getElementById("f-competencia").type === "checkbox" ? document.getElementById("f-competencia").checked : document.getElementById("f-competencia").value,
    atividade: document.getElementById("f-atividade").type === "checkbox" ? document.getElementById("f-atividade").checked : document.getElementById("f-atividade").value,
    dataref: document.getElementById("f-dataref").type === "checkbox" ? document.getElementById("f-dataref").checked : document.getElementById("f-dataref").value
  }));
});
mostrar(calcular({
    competencia: document.getElementById("f-competencia").type === "checkbox" ? document.getElementById("f-competencia").checked : document.getElementById("f-competencia").value,
    atividade: document.getElementById("f-atividade").type === "checkbox" ? document.getElementById("f-atividade").checked : document.getElementById("f-atividade").value,
    dataref: document.getElementById("f-dataref").type === "checkbox" ? document.getElementById("f-dataref").checked : document.getElementById("f-dataref").value
}));
