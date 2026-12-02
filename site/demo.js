// Terminal de démonstration : exemple, thème, taille et style.
// Les exemples (window.LM_SAMPLES, samples.js) sont colorés par rôle ANSI ;
// « Votre texte » montre la zone de saisie, dont le contenu est conservé.
const terminal = document.querySelector(".terminal");
const sample = document.querySelector(".sample");
const screen = document.querySelector(".screen");
const sampleSelect = document.querySelector("#sample");
const themeSelect = document.querySelector("#theme");
const size = document.querySelector("#size");
const sizeOut = document.querySelector("#size-out");
const status = document.querySelector("#demo-status");
const lang = document.documentElement.lang === "fr" ? "fr" : "en";
const samples = (window.LM_SAMPLES && window.LM_SAMPLES[lang]) || [];
const pt = (px) => Math.round(px * 0.75 * 10) / 10;
const label = (select) => select.options[select.selectedIndex].text;

function announce() {
  status.textContent = `${label(sampleSelect)}, ${label(themeSelect)}`;
}

function showSample() {
  const own = sampleSelect.value === "own";
  screen.hidden = !own;
  sample.hidden = own;
  if (!own) {
    const s = samples.find((x) => x.id === sampleSelect.value);
    sample.innerHTML = s ? s.html : "";
    sample.setAttribute("aria-label", `${label(sampleSelect)} — ${label(themeSelect)}`);
  }
}

function setTheme() {
  terminal.dataset.theme = themeSelect.value;
  if (!sample.hidden) sample.setAttribute("aria-label", `${label(sampleSelect)} — ${label(themeSelect)}`);
}

function setSize() {
  for (const el of [sample, screen]) el.style.fontSize = size.value + "px";
  sizeOut.textContent = `${size.value} px (${pt(size.value)} pt)`;
}

// Paramètres d'URL ?sample=…&theme=… (liens directs, captures de contrôle)
const params = new URLSearchParams(location.search);
for (const [key, select] of [["sample", sampleSelect], ["theme", themeSelect]]) {
  const v = params.get(key);
  if (v && [...select.options].some((o) => o.value === v)) select.value = v;
}

sampleSelect.addEventListener("change", () => { showSample(); announce(); });
themeSelect.addEventListener("change", () => { setTheme(); announce(); });
size.addEventListener("input", setSize);

for (const button of document.querySelectorAll(".styles button")) {
  button.addEventListener("click", () => {
    for (const other of document.querySelectorAll(".styles button")) {
      other.setAttribute("aria-pressed", String(other === button));
    }
    for (const el of [sample, screen]) {
      el.style.fontWeight = button.dataset.weight;
      el.style.fontStyle = button.dataset.style;
    }
  });
}

setTheme();
showSample();
setSize();
