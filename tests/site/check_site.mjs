// Vérifications de la démo du site (thèmes, exemples, pages). `node tests/site/check_site.mjs`
import { readFileSync, existsSync } from "node:fs";
import vm from "node:vm";

const site = new URL("../../site/", import.meta.url);
const read = (p) => readFileSync(new URL(p, site), "utf8");
const errors = [];
const check = (ok, msg) => { if (!ok) errors.push(msg); };

const THEMES = ["luciole", "xterm", "light", "solarized", "gruvbox", "dracula"];
const IDS = ["shell", "git", "python", "rust", "js", "log"];
const VARS = ["--bg", "--fg", "--cursor", "--selection", ...Array.from({ length: 16 }, (_, i) => `--c${i}`)];

// Thèmes : 20 variables chacun
const css = read("style.css");
for (const t of THEMES) {
  const m = css.match(new RegExp(`\\.terminal\\[data-theme="${t}"\\]\\s*\\{([^}]*)\\}`));
  check(m, `thème ${t} absent de style.css`);
  if (m) for (const v of VARS) check(new RegExp(`${v}\\s*:`).test(m[1]), `thème ${t} : ${v} manquant`);
}

// Exemples
if (!existsSync(new URL("samples.js", site))) {
  errors.push("site/samples.js absent");
} else {
  const ctx = { window: {} };
  vm.runInNewContext(read("samples.js"), ctx);
  const S = ctx.window.LM_SAMPLES;
  check(S && S.en && S.fr, "LM_SAMPLES.en / .fr absents");
  let all = "";
  for (const lang of ["en", "fr"]) {
    const list = (S && S[lang]) || [];
    check(JSON.stringify(list.map((s) => s.id)) === JSON.stringify(IDS), `${lang} : ids ${list.map((s) => s.id)} ≠ ${IDS}`);
    for (const s of list) {
      const lines = s.html.replace(/\n$/, "").split("\n").length;
      check(lines <= 14, `${lang}/${s.id} : ${lines} lignes (> 14)`);
      check(s.label, `${lang}/${s.id} : pas de libellé`);
      check(!/style=|#[0-9a-f]{3,6}\b/i.test(s.html), `${lang}/${s.id} : couleur écrite en dur`);
      for (const [, cls] of s.html.matchAll(/class="([^"]*)"/g))
        for (const c of cls.split(/\s+/)) check(/^(c([0-9]|1[0-5])|b)$/.test(c), `${lang}/${s.id} : classe ${c}`);
      for (const [, tag] of s.html.matchAll(/<\/?([a-z]+)/g)) check(tag === "span", `${lang}/${s.id} : balise <${tag}>`);
      all += s.html;
    }
  }
  const text = all.replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
  for (const needle of ["ď", "Il1", "O0"]) check(text.includes(needle), `aucun exemple ne contient ${needle}`);
}

// Pages
const order = (html, sel) => [...(html.match(new RegExp(`<select id="${sel}"[\\s\\S]*?</select>`)) || [""])[0]
  .matchAll(/<option value="([^"]+)"/g)].map((m) => m[1]);
for (const page of ["index.html", "fr/index.html"]) {
  const html = read(page);
  for (const needle of ['<select id="sample"', '<select id="theme"', '<pre class="sample"', '<textarea class="screen"', 'aria-live="polite"'])
    check(html.includes(needle), `${page} : ${needle} manquant`);
  const iS = html.indexOf("samples.js"), iD = html.indexOf("demo.js");
  check(iS > 0 && iS < iD, `${page} : samples.js doit être chargé avant demo.js`);
  check(JSON.stringify(order(html, "theme")) === JSON.stringify(THEMES), `${page} : thèmes ${order(html, "theme")}`);
  check(JSON.stringify(order(html, "sample")) === JSON.stringify([...IDS, "own"]), `${page} : exemples ${order(html, "sample")}`);
}

if (errors.length) { console.error(errors.join("\n")); process.exit(1); }
console.log("ok");
