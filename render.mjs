// Zamienia teksty z wzorami $...$ na HTML (KaTeX). Wejście i wyjście: tablica JSON.
import katex from "katex";
import { readFileSync } from "node:fs";

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
// Jak w polskim składzie: jednoliterowe spójniki i liczby nie zostają na końcu wiersza.
const typo = (s) => s.replace(/(^|[ (])((?:[aiouwzAIOUWZ]|\d+(?:,\d+)?) [^\s<]+)/g, '$1<span class="nw">$2</span>');

const render = (s) =>
  s.split(/\$([^$]+)\$/).map((part, i) => i % 2
    ? katex.renderToString(part, { throwOnError: true, strict: "error", trust: false, output: "htmlAndMathml" })
    : typo(esc(part))).join("");

const input = JSON.parse(readFileSync(0, "utf8"));
const out = [];
for (const s of input) {
  if ((s.match(/\$/g) || []).length % 2) throw new Error("Nieparzysta liczba znaków $: " + s);
  try { out.push(render(s)); } catch (e) { throw new Error(e.message + "\n  w: " + s); }
}
process.stdout.write(JSON.stringify(out));
