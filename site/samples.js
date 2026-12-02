// Exemples de la démo, colorés par rôle de couleur de terminal (0–15), comme
// une sortie ANSI. Notation : {{2|texte}} = couleur 2 ; {{b1|texte}} = gras,
// couleur 1 ; {{b|texte}} = gras seul. Le reste est du texte brut. Une
// accolade juste avant la fermeture ({{2|{a}}}) reste dans le morceau.
(function () {
  const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const span = (code, text) => {
    const cls = [];
    if (code.startsWith("b")) { cls.push("b"); code = code.slice(1); }
    if (code) cls.push("c" + code);
    return `<span class="${cls.join(" ")}">${esc(text)}</span>`;
  };
  const ansi = (src) => {
    let out = "", last = 0;
    for (const m of src.matchAll(/\{\{(b?\d{0,2})\|([\s\S]*?)\}\}(?!\})/g)) {
      out += esc(src.slice(last, m.index)) + span(m[1], m[2]);
      last = m.index + m[0].length;
    }
    return out + esc(src.slice(last));
  };
  const P = (dir) => `{{b2|ana@laptop}}:{{b4|${dir}}}$ `;

  const shared = {
    rust: (msg) => ansi(`{{5|fn}} {{4|main}}() {
    {{5|let}} words = {{6|vec!}}[{{2|"ďalší"}}, {{2|"Il1|"}}, {{2|"O0o"}}];
    {{5|let}} total: {{3|u8}} = words.{{4|len}}();
    {{6|println!}}({{2|"{total} ${msg}"}});
}
${P("~/projects/demo")}cargo build
{{b2|   Compiling}} demo v0.1.0 (/home/ana/projects/demo)
{{b9|error[E0308]}}{{b|: mismatched types}}
 {{b12|-->}} src/main.rs:3:21
  {{b12||}}
{{b12|3}} {{b12||}}     let total: u8 = words.len();
  {{b12||}}                {{b12|--}}   {{b9|^^^^^^^^^^^}} {{b9|expected \`u8\`, found \`usize\`}}
{{b9|error}}{{b|: could not compile \`demo\` (bin "demo") due to 1 previous error}}`),
  };

  window.LM_SAMPLES = {
    en: [
      { id: "shell", label: "Shell session", html: ansi(`${P("~/projects/luciole-mono")}ls -l
total 24
drwxr-xr-x 2 ana ana 4096 Dec  2 09:14 {{b4|dist}}
-rw-r--r-- 1 ana ana 1789 Dec  2 09:14 README.md
-rwxr-xr-x 1 ana ana  912 Nov 28 17:03 {{b2|build.py}}
${P("~/projects/luciole-mono")}grep -c {{3|"Il1|O0o"}} loďka.txt
3
${P("~/projects/luciole-mono")}rm config.py.bak
{{1|rm: cannot remove 'config.py.bak': No such file or directory}}
${P("~/projects/luciole-mono")}echo $? {{8|# exit status → 1}}
1
${P("~/projects")}`) },
      { id: "git", label: "Git", html: ansi(`${P("~/projects/luciole-mono")}git log --oneline -3
{{3|a7ec8be}} {{3|(}}{{b6|HEAD -> }}{{b2|main}}{{3|, }}{{b1|origin/main}}{{3|)}} feat: smaller caron on ď
{{3|853e526}} feat: optical spacing for I, l and 1
{{3|fb45fcc}} fix: r without serif, {0} vs [O]
${P("~/projects/luciole-mono")}git diff --stat
 build.py  | 4 {{2|++++}}
 config.py | 3 {{2|++}}{{1|-}}
${P("~/projects/luciole-mono")}git diff config.py
{{b|diff --git a/config.py b/config.py}}
{{6|@@ -78,3 +78,4 @@}} SEPARATION = 25
{{1|-SIDE_MIN_SCALE = 0.6   # O0 Il1|}}
{{2|+SIDE_MIN_SCALE = 0.5   # O0 Il1|}}
{{2|+SIDE_ACCENT = {"dcaron": (0.6, 25, 830)}}}
 KEEP_GAPS = 0.6`) },
      { id: "python", label: "Python", html: ansi(`{{5|from}} pathlib {{5|import}} Path


{{5|def}} {{4|count_glyphs}}(path: Path, wanted: {{6|str}} = {{2|"Il1|O0o"}}) -> {{6|dict}}[{{6|str}}, {{6|int}}]:
    {{2|"""Count the ambiguous characters in a file."""}}
    text = path.{{4|read_text}}(encoding={{2|"utf-8"}})
    counts = {ch: text.{{4|count}}(ch) {{5|for}} ch {{5|in}} wanted}
    {{5|if not}} {{6|any}}(counts.{{4|values}}()):  {{8|# nothing found → error}}
        {{5|raise}} {{6|ValueError}}({{2|f"no match in }}{path!r}{{2|"}})
    {{5|return}} counts


{{6|print}}({{4|count_glyphs}}(Path({{2|"loďka.txt"}})))  {{8|# {'I': 1, 'l': 3, '0': 0}}}`) },
      { id: "rust", label: "Rust + cargo error", html: shared.rust("bytes") },
      { id: "js", label: "TypeScript", html: ansi(`{{8|// Theme loader — {} [] () O0 Il1|}}
{{5|type}} {{6|Theme}} = {{2|"light"}} | {{2|"dark"}};

{{5|export async function}} {{4|loadTheme}}(name: {{6|Theme}}): {{6|Promise}}<{{6|void}}> {
  {{5|const}} res = {{5|await}} {{4|fetch}}({{2|\`/themes/\${name}.json\`}});
  {{5|if}} (!res.ok) {{5|throw new}} {{6|Error}}({{2|\`theme not found: \${name}\`}});
  {{5|const}} { colors = [] } = {{5|await}} res.{{4|json}}();
  colors.{{4|forEach}}((c, i) => root.{{4|setProperty}}({{2|\`--c\${i}\`}}, c));
  console.{{4|log}}({{2|\`\${colors.length} colours\`}}, {{3|0x10}} === {{3|16}});
}`) },
      { id: "log", label: "Server log", html: ansi(`{{8|2026-12-02 09:14:03.217}} {{2|INFO }} {{6|server}}  listening on 0.0.0.0:8080
{{8|2026-12-02 09:14:05.004}} {{2|INFO }} {{6|http  }}  GET /fonts/LucioleMono-Regular.ttf {{2|200}} 137 KB 3 ms
{{8|2026-12-02 09:14:05.112}} {{3|WARN }} {{6|cache }}  miss for key "Il1|O0o" (ttl=0)
{{8|2026-12-02 09:14:07.981}} {{b1|ERROR}} {{6|db    }}  connection refused: 10.0.0.1:5432 (retry 1/3)
{{8|2026-12-02 09:14:08.990}} {{2|INFO }} {{6|db    }}  reconnected after 1009 ms
{{8|2026-12-02 09:14:09.420}} {{4|DEBUG}} {{6|upload}}  "loďka.png": 0 bytes, skipped
{{8|2026-12-02 09:14:10.001}} {{2|INFO }} {{6|http  }}  GET /api/v1/items?id=O0Il1 {{3|404}} 0 ms`) },
    ],
    fr: [
      { id: "shell", label: "Session shell", html: ansi(`${P("~/projets/luciole-mono")}ls -l
total 24
drwxr-xr-x 2 ana ana 4096 déc.  2 09:14 {{b4|dist}}
-rw-r--r-- 1 ana ana 1789 déc.  2 09:14 README.md
-rwxr-xr-x 1 ana ana  912 nov. 28 17:03 {{b2|build.py}}
${P("~/projets/luciole-mono")}grep -c {{3|"Il1|O0o"}} loďka.txt
3
${P("~/projets/luciole-mono")}rm config.py.bak
{{1|rm: impossible de supprimer 'config.py.bak': Aucun fichier ou dossier de ce nom}}
${P("~/projets/luciole-mono")}echo $? {{8|# code de sortie → 1}}
1
${P("~/projets")}`) },
      { id: "git", label: "Git", html: ansi(`${P("~/projets/luciole-mono")}git log --oneline -3
{{3|a7ec8be}} {{3|(}}{{b6|HEAD -> }}{{b2|main}}{{3|, }}{{b1|origin/main}}{{3|)}} feat: caron de ď réduit
{{3|853e526}} feat: chasse optique pour I, l et 1
{{3|fb45fcc}} fix: r sans empattement, {0} ou [O]
${P("~/projets/luciole-mono")}git diff --stat
 build.py  | 4 {{2|++++}}
 config.py | 3 {{2|++}}{{1|-}}
${P("~/projets/luciole-mono")}git diff config.py
{{b|diff --git a/config.py b/config.py}}
{{6|@@ -78,3 +78,4 @@}} SEPARATION = 25
{{1|-SIDE_MIN_SCALE = 0.6   # O0 Il1|}}
{{2|+SIDE_MIN_SCALE = 0.5   # O0 Il1|}}
{{2|+SIDE_ACCENT = {"dcaron": (0.6, 25, 830)}}}
 KEEP_GAPS = 0.6`) },
      { id: "python", label: "Python", html: ansi(`{{5|from}} pathlib {{5|import}} Path


{{5|def}} {{4|compter_glyphes}}(chemin: Path, cherches: {{6|str}} = {{2|"Il1|O0o"}}) -> {{6|dict}}[{{6|str}}, {{6|int}}]:
    {{2|"""Compte les caractères ambigus d'un fichier."""}}
    texte = chemin.{{4|read_text}}(encoding={{2|"utf-8"}})
    nombres = {c: texte.{{4|count}}(c) {{5|for}} c {{5|in}} cherches}
    {{5|if not}} {{6|any}}(nombres.{{4|values}}()):  {{8|# rien trouvé → erreur}}
        {{5|raise}} {{6|ValueError}}({{2|f"aucune occurrence dans }}{chemin!r}{{2|"}})
    {{5|return}} nombres


{{6|print}}({{4|compter_glyphes}}(Path({{2|"loďka.txt"}})))  {{8|# {'I': 1, 'l': 3, '0': 0}}}`) },
      { id: "rust", label: "Rust + erreur cargo", html: shared.rust("octets") },
      { id: "js", label: "TypeScript", html: ansi(`{{8|// Chargement d'un thème — {} [] () O0 Il1|}}
{{5|type}} {{6|Theme}} = {{2|"clair"}} | {{2|"sombre"}};

{{5|export async function}} {{4|chargerTheme}}(nom: {{6|Theme}}): {{6|Promise}}<{{6|void}}> {
  {{5|const}} rep = {{5|await}} {{4|fetch}}({{2|\`/themes/\${nom}.json\`}});
  {{5|if}} (!rep.ok) {{5|throw new}} {{6|Error}}({{2|\`thème introuvable : \${nom}\`}});
  {{5|const}} { couleurs = [] } = {{5|await}} rep.{{4|json}}();
  couleurs.{{4|forEach}}((c, i) => racine.{{4|setProperty}}({{2|\`--c\${i}\`}}, c));
  console.{{4|log}}({{2|\`\${couleurs.length} couleurs\`}}, {{3|0x10}} === {{3|16}});
}`) },
      { id: "log", label: "Journal de serveur", html: ansi(`{{8|2026-12-02 09:14:03.217}} {{2|INFO }} {{6|serveur}} écoute sur 0.0.0.0:8080
{{8|2026-12-02 09:14:05.004}} {{2|INFO }} {{6|http   }} GET /fonts/LucioleMono-Regular.ttf {{2|200}} 137 Ko 3 ms
{{8|2026-12-02 09:14:05.112}} {{3|WARN }} {{6|cache  }} clé absente : "Il1|O0o" (ttl=0)
{{8|2026-12-02 09:14:07.981}} {{b1|ERROR}} {{6|bd     }} connexion refusée : 10.0.0.1:5432 (essai 1/3)
{{8|2026-12-02 09:14:08.990}} {{2|INFO }} {{6|bd     }} reconnecté après 1009 ms
{{8|2026-12-02 09:14:09.420}} {{4|DEBUG}} {{6|envoi  }} « loďka.png » : 0 octet, ignoré
{{8|2026-12-02 09:14:10.001}} {{2|INFO }} {{6|http   }} GET /api/v1/items?id=O0Il1 {{3|404}} 0 ms`) },
    ],
  };
})();
