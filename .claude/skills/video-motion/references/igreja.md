# Igreja Cidade do Amor / Ministério do Amor — motion, telão e curtas

Projetos no Mac: `/Users/caiofabio/Documents/Igreja Cidade do Amor/` → `video/<projeto>/`, saídas em `video/saida/`, banners em `docs/banners/`, banco de elementos em `docs/pesquisa_banners/banco_elementos/`. Skill irmã: `.claude/skills/design-motion/` (banners/peças).

## Specs
- **Telão/painel LED:** 1920×1080 16:9 (reorganizar composição para outras proporções, nunca esticar; previstas 32:9 e 4K). 24 fps em curta cinematográfico; 30 fps em motion (60 só se o LED suportar).
- **Social:** 1080×1920 9:16, 30 fps; feed quando pedido. Banners estáticos 2160×3840.
- **Rascunho rápido:** 540×960 a 15 fps ou 1280×720.
- **Sempre 2 versões finais:** `_1080p` (crf 18–19, preset slow) e `_celular` (1280×720, ~26 MB).
- Durações de referência: welcome 45–60 s em loop sem corte (funciona sem áudio); vinheta 30–35 s; motion de evento 20–25 s; loop de banner LED 20 s; curta 2:00–2:40 ("quero mais curto"); loop de consagração 2–3 min **sem começo/meio/fim**.

## Pacote de entrega para culto
Vídeo completo · versão **ensaio** com marcação técnica (entrada da banda — nunca na versão exibida) · versão limpa · **loop sem áudio** da última tela · áudios isolados (narração, trilha, SFX, master) · `timeline.json` · README/`GUIA_TECNICO.md` com BPM, tom, ponto de entrada da banda, sugestão de luz.
Nomes: `1_CULTO_boas-vindas_e_filme_FullHD.mp4`, `2_filme_sem_boas-vindas_FullHD.mp4`, `3_ENSAIO_com-marcacao.mp4`, `4_LOOP_final_FullHD.mp4`.
Drive: Meu Drive → "Vídeos Igreja Cidade do Amor" → subpasta do projeto. **Sempre trazer o link.**
Testar no telão e nas caixas da igreja antes do culto.

## Áudio para o PA da igreja (regra crítica)
"No celular ficou muito bom, mas nas caixas da igreja ficou estourando… muito grave… não dá para entender a voz."
- Alvo **−16 a −18 LUFS**, pico ≤ −1,5 dBTP. **Não usar loudnorm que achata** — ganho fixo + limitador + compressão leve.
- **Voz:** HPF 120 Hz (2×) · 250 Hz −4 · 1,2 kHz +1,5 · 3 kHz +4 · 5,5 kHz +2,5 · 9 kHz +2,5.
- **Música:** HPF 45 Hz · shelf 150 Hz −6 dB · −3 dB geral · **−16 dB sob a voz** (−5 nos respiros) · −7 dB quando entra fogo/banda.
- **SFX:** −14 dB, só os essenciais (vento, pedra, prensa, pingos, derramar, mar). "Sons complementares muito altos… desnecessários."
- **Master:** HPF 50 Hz · 1 kHz +2 · 3,2 kHz +3 · shelf 6 kHz +3.
- Música nunca para seca: desce lentamente até a conclusão. Transição de música imperceptível.
- Deixar música baixa onde a banda vai entrar; seguir tom/BPM da 1ª música do louvor; banda entra no "1" da contagem "3, 2, 1".

## Identidade visual
- **Logo oficial:** casinha + coração apoiada numa mão (Drive "Ministério do Amor (Logos PNG)" → "Base"). Não confundir com a logo do AMA (mulheres).
- **Preferência: logo sem escrita**, pequena, embaixo, no tom da peça; casinha em tom mais claro, só o coração muda de cor, **nunca vermelho puro**. Logo final: contorno suave desenhando → preenchimento → brilho.
- Capas de vídeo sem "MINISTÉRIO DO AMOR" escrito.
- Paletas por peça (exemplos aprovados):
  - Welcome: azul elétrico #0548F5, #1248D8, #092B92, #071B4F, #67D5EF, #E3F4F0, #F5F5F0, #141414.
  - Declarações proféticas: #06080C, #081222, #102744, #344358, #F3F2ED, âmbar #B87D42, dourado #D09B5D (esquenta conforme cresce, sem virar fundo vermelho/laranja).
  - Quarta Profética: vermelho/coral #E8735A ("A cor continuar vermelha").
  - Liderança: laranja #FF7A00, #171513, creme #F6ECDD, marinho.
  - Amor News: #FF2600, creme #F4F1EA, roxo #2B0B3F, marinho #0B1B3F, amarelo #FFD36B.
  - Curta "O Preço da Unção": branco quente, marfim, dourado envelhecido, preto, marrom.
- **Fontes:** máx. 2 famílias por peça. Motion: League Gothic, Instrument Serif, Sacramento, Archivo, Bodoni Moda, DM Serif Display, Playfair, Inter Tight, Space Grotesk, Manrope. Banners: Anton, Montserrat. "Fonte mais chique"/solene: **Cinzel** (títulos/referências dourado) + **Cormorant Garamond itálico** (versículos, branco quente).
- Estilo: editorial, sofisticado, **multigeracional** (nem adolescente, nem infantil), grão e textura, nuvens fotorrealistas, luz atmosférica, espaço negativo. Banner: letras gigantes de fundo + foto tratada + camadas.

## Linguagem de motion
- **Regra central:** "nunca colocar um texto sem um fundo animado com elementos… fica uma cara muito de amador". Vários elementos em movimento, nada de "só entrando letra", "bem pensado, bem projetado".
- Partitura (welcome): batida 20 frames (90 bpm) · easings: pouso `cubic-bezier(0.16,1,0.3,1)` e passagem `(0.76,0,0.24,1)` · só 3 transições (push para cima, mergulho na luz, cortina de nuvem) · sem crossfade · stagger na ordem de leitura · push de câmera ≤ 3,5% · loop contínuo.
- Alternar intensidades: contemplativa / editorial / impacto. Transições com continuidade (nuvem que revela, palavra que vira máscara). Kinetic type, mask reveal, parallax.
- **Agradou em social/reels:** legenda palavra por palavra com palavra-chave na cor da peça; letras de fundo deslizando; foto saindo do desfoque; data em "caça-níquel"; selo desenhado traço a traço; coração pulsando no beat; faixa de luz passando no título; **sons "tuk/plug"** a cada informação.
- Declarações: palavras-chave grandes (RENDIDO, FOGO, PRESENÇA…) ~4–5 s cada; última fica parada enquanto a banda assume.
- Fogo: real, **permanente e ao fundo**, sem atrapalhar leitura, sem entrar/sair toda hora.
- Aproveitar a cena inteira em vez de cortar curto; início pode ser mais lento.
- Vinheta seguida de apresentador: sem agenda/eventos dentro dela.

## Curta cinematográfico (ex.: "O Preço da Unção")
- Referência do próprio Caio: "cinema histórico de alto padrão, paleta terrosa, dourados naturais, sombras profundas, contraste controlado, pele realista, granulação discreta".
- **Proibido:** brilho sobrenatural artificial, excesso de nitidez, saturação exagerada, filtros pesados; flashes, giros, zooms exagerados, slides; efeitos de suspense (riser, silêncio total, impacto grave) — "o vídeo é de emoção, profético, e trouxe algo nada a ver".
- Look "Óleo e Barro" (LUT própria): verde→oliva, azul→cinza-aço, sombras marrons, altas luzes marfim; elemento-símbolo (azeite) como cor mais viva (+12% sat., resto −8%); halation, grão 35 mm, vinheta. Transições: match cut, J/L-cut, dissolve 1 s.
- Câmera **em movimento** ("não quero câmera quase parada… é profético, de movimento"); camadas de luz/poeira suaves, não invasivas.
- Texto: grande (aumentou 40%), centralizado, legível, **placa de vidro fosco suave** atrás, sem ficar "marcado"; não demorar a sair; frase-chave pode ter escrita manual lenta.
- Fotos de pessoas (pastores): recortadas sem logos/letrinhas, P&B/acinzentadas, **ocupando a tela**, mural em quadros iguais com fileiras em movimento, sem laterais escuras, nunca estáticas, nunca cabeça cortada, nome nunca sobre o rosto.
- Final: terminar **alto, emocional, motivador**, música mais alta. Fade para preto + ~3 s de silêncio quando há ato ao vivo em seguida.
- Termo correto: **"ordenação pastoral"** (não "consagração").
- Loop de fundo de cerimônia: realista, "não é o centro das atenções", layout envelhecido, versículos trocando.

## Música
- Música é a fonte principal de emoção ("senti falta da música de fundo").
- Já usadas com permissão: "Lindo Momento" (Julliany Souza — cantada + playback sincronizadas, cantada forte em "Pôs azeite em minha cabeça"), "Vem Como Labareda de Fogo" (Jefferson & Suellen), "Me Atraiu" (Gabriela Rocha — aviso: Instagram pode silenciar).
- Regra: só trilha própria, licenciada ou autorizada; SFX CC0/CC BY (Openverse) com `CREDITOS.md`.
- **Não inserir trechos cantados picados na trilha** ("as inserções das músicas ficou muito ruim").
- Falas reais de pastores (isoladas com demucs/audio-separator) funcionam bem em vinheta.

## Processo específico
- Briefing completo → direção → styleframes → provas de movimento → **rascunho rápido** → motion completo → QA. "Não avance para animação completa antes da validação da direção artística." "Antes de render completo, traga rascunhos."
- Pode pedir só um trecho para aprovar ("faz só os últimos 25 segundos").
- Clipes de IA (Veo/Flow, nano-banana, Gemini) são **gerados pelo Caio**; Claude não gera vídeo com IA sem autorização. "Não gerar novos vídeos com IA" quando ele disser; vídeo de IA "artificial" é rejeitado. Trocar fotos de IA da congregação por fotos reais do Drive.
- "Não contratar serviços pagos sem autorização."
- Commit/push por versão (cuidado: vídeo grande trava push — usar Drive para os pesados).
- Às vezes encerra cedo ("Já está bom… não precisa mexer mais") — respeitar.
- Evitar frases de interação ("Cumprimente quem está ao seu lado").
