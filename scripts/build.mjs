// Copia la app y sus recursos (iconos y tipografías) a www/ para que funcione 100% sin internet.
import { mkdirSync, copyFileSync, writeFileSync, rmSync } from "node:fs";
const nm = "node_modules/";
rmSync("www", { recursive: true, force: true });
mkdirSync("www/vendor/fonts", { recursive: true });
for (const f of ["index.html","manifest.webmanifest","icon-192.png","icon-512.png"]) copyFileSync("src/"+f, "www/"+f);
copyFileSync(nm + "lucide/dist/umd/lucide.min.js", "www/vendor/lucide.min.js");
const fonts = [
  ["Atkinson Hyperlegible", 400, "@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2"],
  ["Atkinson Hyperlegible", 700, "@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2"],
  ["Fraunces", 600, "@fontsource/fraunces/files/fraunces-latin-600-normal.woff2"],
  ["Fraunces", 700, "@fontsource/fraunces/files/fraunces-latin-700-normal.woff2"],
];
let css = "";
for (const [family, weight, src] of fonts) {
  const file = src.split("/").pop();
  copyFileSync(nm + src, "www/vendor/fonts/" + file);
  css += `@font-face{font-family:"${family}";font-weight:${weight};font-style:normal;font-display:swap;src:url(fonts/${file}) format("woff2")}\n`;
}
writeFileSync("www/vendor/fonts.css", css);
console.log("www/ listo");
