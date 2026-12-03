#!/usr/bin/env node
// Uso: node render.mjs <dados.json> <pasta-saida>
// Gera um PNG por formato a partir de assets/modelos/<modelo>.html.
// - Placeholders: {{campo}}, {{a.b}}, seções {{#campo}}...{{/campo}} (se preenchido) e {{^campo}}...{{/campo}} (se vazio).
// - "titulo" aceita *palavra* para destacar com a cor de destaque.
// - "data" (AAAA-MM-DD) vira "SÁB • 12 DEZ" — o dia da semana é calculado, nunca digitado.
// - Caminhos locais em foto_url/fundo_url/logo_url são convertidos para file://.
// - logo_posicao: centro | esquerda | direita (default centro). logo_url = PNG/SVG transparente SÓ do símbolo.
// - elementos: [{ "url": "luz.png", "blend": "screen", "opacidade": 0.8, "estilo": "right:0;top:0;width:60%" }]
//   Sem logo_url, usa o símbolo oficial em assets/marca/logo-simbolo.png (casa + coração + mão, sem escrita).
//   "logo_url": false desliga a logo e o render marca o lugar com um círculo tracejado — a peça NÃO pode ser entregue assim.
import { readFileSync, mkdirSync, existsSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [, , dadosPath, saida = './saida'] = process.argv;
if (!dadosPath) { console.error('Uso: node render.mjs <dados.json> <pasta-saida>'); process.exit(1); }
const here = dirname(fileURLToPath(import.meta.url));
const d = JSON.parse(readFileSync(dadosPath, 'utf8'));
const tpl = readFileSync(join(here, '..', 'assets', 'modelos', `${d.modelo || 'impacto'}.html`), 'utf8');

const DIAS = ['DOM', 'SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SÁB'];
const MESES = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ'];
function dataTexto(iso, fim) {
  const p = s => { const [y, m, dd] = s.split('-').map(Number); return new Date(y, m - 1, dd); };
  const a = p(iso);
  if (fim) { const b = p(fim); return `${a.getDate()} A ${b.getDate()} ${MESES[b.getMonth()]}`; }
  return `${DIAS[a.getDay()]} • ${a.getDate()} ${MESES[a.getMonth()]}`;
}
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const MIME = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', svg: 'image/svg+xml' };
// arquivos locais viram data URL (o navegador bloqueia file:// em páginas geradas)
const asUrl = v => {
  if (!v) return '';
  if (/^(https?:|data:)/.test(v)) return v;
  const p = v.startsWith('file:') ? fileURLToPath(v) : resolve(dirname(dadosPath), v);
  if (!existsSync(p)) { console.warn(`⚠️  arquivo não encontrado: ${p}`); return ''; }
  const ext = p.split('.').pop().toLowerCase();
  return `data:${MIME[ext] || 'application/octet-stream'};base64,${readFileSync(p).toString('base64')}`;
};
const get = (o, k) => k.split('.').reduce((x, y) => x?.[y], o);

const LOGO_PADRAO = join(here, '..', 'assets', 'marca', 'logo-simbolo.png');
if (!d.logo_url && d.logo_url !== false && existsSync(LOGO_PADRAO)) d.logo_url = 'file://' + LOGO_PADRAO;
const base = { ...d,
  ...(d.data ? (() => { const [y, mo, dd] = d.data.split('-').map(Number); const dt = new Date(y, mo - 1, dd);
    return { dia_semana: DIAS[dt.getDay()], dia: String(dd).padStart(2, '0'), mes: MESES[mo - 1], ano: String(y) }; })() : {}),
  data_texto: d.data_texto || (d.data ? dataTexto(d.data, d.data_fim) : ''),
  titulo_html: esc(d.titulo).replace(/\*(.+?)\*/g, '<span>$1</span>'),
  foto_url: asUrl(d.foto_url), fundo_url: asUrl(d.fundo_url), logo_url: asUrl(d.logo_url),
  logo_posicao: ['centro', 'esquerda', 'direita'].includes(d.logo_posicao) ? d.logo_posicao : 'centro',
  elementos_html: (d.elementos || []).map(e => `<img class="elemento" src="${asUrl(e.url)}" style="mix-blend-mode:${e.blend || 'normal'};opacity:${e.opacidade ?? 1};${e.estilo || 'inset:0;width:100%;height:100%;object-fit:cover'}">`).join('\n') };
if (!d.logo_url) console.warn('⚠️  Sem logo_url: a regra fixa exige o símbolo da igreja. Peça o arquivo antes de entregar.');

function fill(t, ctx) {
  t = t.replace(/\{\{#([\w.]+)\}\}([\s\S]*?)\{\{\/\1\}\}/g, (_, k, inner) => get(ctx, k) ? inner : '');
  t = t.replace(/\{\{\^([\w.]+)\}\}([\s\S]*?)\{\{\/\1\}\}/g, (_, k, inner) => get(ctx, k) ? '' : inner);
  return t.replace(/\{\{([\w.]+)\}\}/g, (_, k) => ['titulo_html', 'elementos_html'].includes(k) ? ctx[k] : esc(get(ctx, k)));
}

// Duas famílias: REDES SOCIAIS (stories + feed) e IGREJA (LED). Padrão: as três peças.
// Fluxo de aprovação: 1º só o FEED. Depois de aprovado: --todos (feed + stories + LED) ou --formatos stories,led.
const TAMANHOS = { feed: [1080, 1350], stories: [1080, 1920], led: [1920, 1080] };
const argv = process.argv.slice(4);
const fi = argv.indexOf('--formatos');
const formatos = fi >= 0 ? Object.fromEntries(argv[fi + 1].split(',').map(f => [f, (d.formatos || {})[f] || TAMANHOS[f]]))
  : argv.includes('--todos') ? (d.formatos || TAMANHOS)
  : { feed: (d.formatos || {}).feed || TAMANHOS.feed };
if (fi < 0 && !argv.includes('--todos')) console.log('ℹ️  Gerando só o FEED para aprovação. Depois de aprovado: --todos (ou --formatos stories,led).');
// Margens seguras em px (onde TODA informação — textos e logo — precisa caber). Espelha references/formatos.md.
const MARGENS = {
  stories: { topo: 250, base: 340, esq: 64, dir: 64 },   // barra do app em cima; campo de resposta/CTA embaixo
  feed:    { topo: 64,  base: 64,  esq: 100, dir: 100 }, // grade do perfil corta 3:4 (≈34 px por lado) + 64 px de respiro
  led:     { topo: 54,  base: 54,  esq: 96,  dir: 96 },  // 5% L / 5% A em 1920×1080
};
const MARGENS_PADRAO = (W, H) => ({ topo: Math.round(H * .05), base: Math.round(H * .05), esq: Math.round(W * .05), dir: Math.round(W * .05) });
if (!existsSync(saida)) mkdirSync(saida, { recursive: true });
const browser = await chromium.launch();
for (const [formato, [W, H]] of Object.entries(formatos)) {
  const pos = d[`logo_posicao_${formato}`];
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.setContent(fill(tpl, { ...base, formato, W, H, ...(pos ? { logo_posicao: pos } : {}) }), { waitUntil: 'networkidle' }).catch(() => {});
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150); // ajustes de layout que dependem da fonte carregada
  // aviso: informação (texto e logo) fora da MARGEM SEGURA do formato (ver references/formatos.md)
  const m = { ...(MARGENS[formato] || MARGENS_PADRAO(W, H)), ...((d.margens || {})[formato] || {}) };
  const estouro = await page.evaluate((m) => [...document.querySelectorAll('.conteudo *, .logo')]
    .filter(e => { const r0 = e.getBoundingClientRect(); if (!r0.width || !r0.height) return false;
      // texto que transborda a própria caixa (scrollWidth) também conta
      const r = { left: r0.left, top: r0.top, bottom: r0.bottom, right: r0.left + Math.max(r0.width, e.scrollWidth) };
      return r.left < m.esq - 1 || r.right > innerWidth - m.dir + 1 || r.top < m.topo - 1 || r.bottom > innerHeight - m.base + 1; })
    .map(e => e.className || e.tagName), m);
  // regra fixa 7: o nome da igreja é CIDADE DO AMOR — nome antigo bloqueia a entrega
  if (/minist[ée]rio\s+do\s+amor|\bAD\s+amor\b/i.test(await page.evaluate(() => document.body.innerText)))
    console.warn(`⚠️  ${formato}: nome antigo da igreja ("Ministério do Amor") → use "CIDADE DO AMOR". Peça não pode ser entregue.`);
  const quebradas = await page.evaluate(() => [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.className || 'img'));
  if (quebradas.length) console.warn(`⚠️  ${formato}: imagem não carregou: ${quebradas.join(', ')}`);
  // regra da logo: não pode cair sobre a foto nem sobre o texto
  const colisao = await page.evaluate(() => {
    const L = document.querySelector('.logo')?.getBoundingClientRect(); if (!L) return 'logo ausente';
    const hit = (a, b) => a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
    const foto = document.querySelector('.fotowrap img');
    if (foto) { // usa a área visível aproximada (centro da imagem), não a caixa inteira
      const r = foto.getBoundingClientRect(), k = .2;
      const core = { left: r.left + r.width * k, right: r.right - r.width * k, top: r.top, bottom: r.bottom };
      if (hit(L, core)) return 'logo sobre a foto';
    }
    if ([...document.querySelectorAll('.conteudo > *')].some(e => hit(L, e.getBoundingClientRect()))) return 'logo sobre o texto';
    return '';
  });
  if (colisao) console.warn(`⚠️  ${formato}: ${colisao} → mude logo_posicao (esquerda/direita) ou use "logo_posicao_${formato}"`);
  const out = join(saida, `${formato}.png`);
  await page.screenshot({ path: out });
  console.log(`${out} (${W}x${H})${estouro.length ? '  ⚠️ fora da margem segura: ' + estouro.join(', ') : ''}`);
  await page.close();
}
await browser.close();
