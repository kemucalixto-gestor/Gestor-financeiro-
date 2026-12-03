# Voz, música e áudio — igreja

## Áudio para o PA da igreja (regra crítica)
Relato: "No celular ficou muito bom, mas lá na igreja, nas caixas de som, ficou estourando… muito grave… não dá para entender a voz. Remova o grave, principalmente na voz, aumente médio e agudo." Depois: "abaixar mais o som de fundo; aumente mais o médio e agudo" → "agora ficou bom".

- Alvo **−16 a −18 LUFS**, pico ≤ −1,5 dBTP. **Não usar loudnorm que achata a dinâmica** — ganho fixo + limitador + compressão leve.
- **Voz:** HPF 120 Hz (2×) · 250 Hz −4 dB · 1,2 kHz +1,5 · 3 kHz +4 · 5,5 kHz +2,5 · 9 kHz +2,5.
- **Música:** HPF 45 Hz · shelf 150 Hz −6 dB · −3 dB geral · **−16 dB sob a voz** (−5 dB nos respiros) · −7 dB quando entra fogo/banda.
- **SFX:** −14 dB, só os essenciais (vento, pedra, prensa, pingos, derramar, mar). "Sons complementares muito altos… desnecessários, bem baixos."
- **Master:** HPF 50 Hz · 1 kHz +2 · 3,2 kHz +3 · shelf 6 kHz +3. Resultado de referência: −16,5 LUFS.
- Para redes (stories/reels) da mesma peça: versão separada a −14 LUFS.

## Narração
- **ElevenLabs** (API direta). TTS local rejeitado: "não está em português, não está com a voz forte". Chave fica só no ambiente/`.env`, nunca no projeto nem no chat.
- **Narrador de curta/declaração:** **Lucas – Deep & Profound** (`GIuLCSVfgJaUuh7hYOY8`), `eleven_multilingual_v2`, similarity 0,8. Escolha do Caio ("Coloca a voz do Lucas").
  - pt-BR, masculina madura, profunda, natural. "Não publicitária, não voz de trailer exageradamente grave, não teatral."
  - Começa contemplativa e cresce até intensidade profética; pausas; última frase lenta; **não acelerar**.
  - Frase-chave ("O Senhor é contigo") com "voz bem forte e com a frase escrita" na tela.
  - Pedidos de ajuste: "mais real", "mais vibrante".
- **Série 3D bíblica:** voz **Will**, tom pastoral ("use o elevenlabs igual o mundo em camadas"): stability 0,12 · similarity 0,75 · style 0,65 · speed 1,05.
- Gerar voz paga só após roteiro aprovado; gerar uma vez. Se ele disser "não precisa regravar, apenas equalizar", resolver na mix.
- **Falas reais dos pastores** (isoladas de reels/pregações com demucs/audio-separator) funcionam muito bem em vinheta e motion: usar o trecho mais forte da pregação. Ex.: "É sério, gente, cuidado", "Calma, gente, calma, é apenas o amor de Deus".
- Declarações/contagem "3, 2, 1" podem ser sem narrador.

## Música
- **Música é a fonte principal de emoção** ("senti falta da música de fundo… a música traz mais emoção").
- Já usadas com permissão do Caio:
  - "Lindo Momento" (Julliany Souza) — cantada + playback sincronizadas; voz da cantora isolada; cantada **forte** em "Pôs azeite em minha cabeça"; dinâmica dirigida por ele ("abaixar a voz em alguns momentos e aumentar nos intervalos da narração", "subir, depois descer"); clímax na batida forte.
  - "Vem Como Labareda de Fogo" (Jefferson & Suellen) — 1ª música do louvor: vídeo segue tom/BPM dela; banda entra no "1" da contagem.
  - "Me Atraiu" (Gabriela Rocha), trecho 2:56–3:16 — avisar que o Instagram pode silenciar.
- Regra do briefing: trilha própria, licenciada ou autorizada (piano, cordas, ambient); prompts para Suno quando faltar trilha. SFX CC0/CC BY (Openverse) com `CREDITOS.md`.
- **Nunca** parar a música seco e deixar só ruído; descer lentamente até a conclusão.
- **Nunca** troca de música perceptível ("precisa ser algo bem suavizado, sem percepção"); nunca duas letras sobrepostas.
- **Não** inserir trechos cantados picados na trilha ("as inserções das músicas ficou muito ruim").
- **Não** usar efeitos de suspense (riser, silêncio total, impacto grave) — "o vídeo é de emoção, profético, e trouxe algo nada a ver".
- Final: terminar **alto, emocional, motivador**, música mais alta. Se houver ato ao vivo em seguida: fade para preto + ~3 s de silêncio.
- Onde a banda vai entrar: música baixa, deixar espaço.
- Social/reels: sons "tuk/plug" quando cada informação entra ("faz um barulhinho de plug, tuk tuk… mais interativo").
