// Raio-X dos Países — pesquisa, explorar e comparar (sem bibliotecas externas)
(function () {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const json = id => { const el = document.getElementById(id); return el ? JSON.parse(el.textContent) : null; };
  const norm = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
  const num = (x, d = 0) => x == null ? "—" : x.toFixed(d).replace(".", ",");
  // Nota geral: sem decimais, exceto se o arredondamento a levasse a um limite de classe que não atinge (54,6 → “54,6”).
  const numNota = x => x != null && [25, 40, 55, 75].some(c => x >= c - 0.5 && x < c) ? num(Math.floor(x * 10) / 10, 1) : num(x);
  const CLASSES = ["Forte", "Moderado", "Intermediário", "Frágil", "Crítico"];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const selo = c => !c ? '<span class="selo selo-na">Sem nota</span>' :
    c.split(" / ").map(p => `<span class="selo selo-${CLASSES.indexOf(p)}">${p}</span>`).join(" ou ");
  const leitura = s => s == null ? "na" : s >= 70 ? "bom" : s >= 40 ? "medio" : "fraco";

  // ---- pesquisa da página inicial
  const form = $("[data-procura]");
  const nomes = json("dados-nomes");
  if (form && nomes) {
    const dl = $("#lista-paises");
    dl.innerHTML = nomes.map(([n]) => `<option value="${esc(n)}">`).join("");
    const ir = () => {
      const q = norm($("#procura").value);
      if (!q) return;
      const m = nomes.find(([n, i]) => norm(n) === q || i.toLowerCase() === q) ||
                nomes.find(([n]) => norm(n).startsWith(q)) || nomes.find(([n]) => norm(n).includes(q));
      if (m) location.href = `paises/${m[1]}.html`;
      else $("#procura").setCustomValidity("País não encontrado"), $("#procura").reportValidity(),
           setTimeout(() => $("#procura").setCustomValidity(""), 1500);
    };
    form.addEventListener("submit", e => { e.preventDefault(); ir(); });
    $("#procura").addEventListener("change", () => { if (nomes.some(([n]) => n === $("#procura").value)) ir(); });
  }

  const paises = json("dados-paises");
  const areas = json("dados-areas");

  const band = p => p.f ? `<img class="bandeira-peq" src="bandeiras/${p.i}.svg" alt="" width="20" height="15" loading="lazy">` : "";

  // ---- explorar
  const lista = $("#ranking");
  if (lista && paises) {
    const params = new URLSearchParams(location.search);
    // só aceita valores que existem no menu (um link antigo ou mal escrito não deixa a lista vazia)
    const usar = (id, v) => { const sel = $("#" + id); if (v && [...sel.options].some(o => o.value === v)) { sel.value = v; return true; } return false; };
    usar("ordem", params.get("ordem"));
    const temClasse = usar("fc", params.get("classe")), temRumo = usar("fm", params.get("rumo"));
    const mf = $("#mais-filtros");     // no celular os filtros extra ficam recolhidos, exceto se a URL já trouxer um
    if (mf && (matchMedia("(min-width: 761px)").matches || temClasse || temRumo)) mf.open = true;
    const com = paises.filter(p => p.s != null);
    const pos = new Map([...com].sort((a, b) => b.s - a.s).map((p, i) => [p.i, i + 1]));
    const render = () => {
      const q = norm($("#q").value), o = $("#ordem").value, r = $("#fr").value, c = $("#fc").value, g = $("#fg").value, m = $("#fm").value;
      const val = p => o === "s" ? p.s : p.b[o];
      let ls = com.filter(p => (!q || norm(p.n).includes(q)) && (!r || p.r === r) &&
        (!c || p.c.split(" / ").includes(c)) && (!g || p.g === g) && (!m || p.m === m) && val(p) != null);
      ls.sort((a, b) => val(b) - val(a));
      const rot = o === "s" ? "nota geral" : areas[o];
      $("#contagem").textContent = `${ls.length} países · ordenados por: ${rot}`;
      lista.innerHTML = ls.map((p, i) => {
        const v = val(p);
        return `<li><a href="paises/${p.i}.html"><span class="r-pos">${o === "s" ? pos.get(p.i) : i + 1}</span>` +
          `<span class="r-nome">${band(p)}${esc(p.n)}<small>${esc(p.r)}${p.mt ? " · " + esc(p.mt) : ""}${p.d ? " · dados limitados" : ""}</small></span><span>${selo(p.c)}</span>` +
          `<span class="r-barra"><span class="barra ${o === "s" ? "" : leitura(v)}"><i style="width:${v}%"></i></span></span>` +
          `<span class="r-nota">${o === "s" ? numNota(v) : num(v)}</span></a></li>`;
      }).join("");
    };
    ["q", "ordem", "fr", "fc", "fg", "fm"].forEach(id => $("#" + id).addEventListener("input", render));
    render();
  }

  // ---- comparar
  const caixa = $("#comparacao");
  if (caixa && paises) {
    const ordenados = [...paises].sort((a, b) => a.n.localeCompare(b.n, "pt"));
    const sels = [...document.querySelectorAll("#escolhas select")];
    const opts = '<option value="">— escolher —</option>' + ordenados.map(p => `<option value="${p.i}">${esc(p.n)}</option>`).join("");
    sels.forEach(s => s.innerHTML = opts);
    const ini = (new URLSearchParams(location.search).get("p") || "").split(",").filter(Boolean);
    const padrao = ["BRA", "PRT", "AGO"];
    sels.forEach((s, k) => s.value = ini[k] || (ini.length ? "" : padrao[k]) || "");
    const porIso = new Map(paises.map(p => [p.i, p]));
    const render = () => {
      const esc_ = sels.map(s => porIso.get(s.value)).filter(Boolean);
      history.replaceState(null, "", "?p=" + esc_.map(p => p.i).join(","));
      if (!esc_.length) { caixa.innerHTML = '<p class="menor">Escolha pelo menos um país.</p>'; return; }
      const n = esc_.length;
      const linha = (rot, vals, melhor) => `<div class="cmp-linha" style="--n:${n}"><div>${rot}</div>` +
        vals.map((v, k) => `<div class="cmp-val${melhor === k ? " cmp-melhor" : ""}">${v}</div>`).join("") + "</div>";
      const melhorDe = xs => { const ok = xs.map((x, k) => [x, k]).filter(([x]) => x != null);
        return n > 1 && ok.length > 1 ? ok.sort((a, b) => b[0] - a[0])[0][1] : -1; };
      let h = `<div class="cmp-linha cmp-cab" style="--n:${n}"><div>País</div>` +
        esc_.map(p => `<div><a href="paises/${p.i}.html">${band(p)}${esc(p.n)}</a></div>`).join("") + "</div>";
      h += linha("Classe", esc_.map(p => selo(p.c)), -1);
      const ss = esc_.map(p => p.s);
      h += linha("<strong>Nota geral</strong>", ss.map(s => `<strong>${numNota(s)}</strong><span class="barra"><i style="width:${s || 0}%"></i></span>`), melhorDe(ss));
      for (const [b, [nome]] of Object.entries(areas)) {
        const vs = esc_.map(p => p.b[b]);
        h += linha(nome, vs.map(v => `<strong>${num(v)}</strong><span class="barra ${leitura(v)}"><i style="width:${v || 0}%"></i></span>`), melhorDe(vs));
      }
      caixa.innerHTML = `<div class="cmp-grelha">${h}</div><p class="menor">Fundo sombreado: a nota mais alta da comparação em cada área. Notas de 0 a 100.</p>`;
    };
    sels.forEach(s => s.addEventListener("change", render));
    render();
  }
})();
