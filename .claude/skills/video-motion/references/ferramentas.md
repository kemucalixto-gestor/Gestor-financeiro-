# Ferramentas e pipeline técnico

## Escolha do motor
| Necessidade | Ferramenta |
|---|---|
| VMC padrão (curiosidade 3D) | **Motor 3D V2**: three.js + Remotion (`@remotion/three`) |
| Estilo "Você construiu" / poço canadense, cenas com corte de terreno | **Blender 5.2** headless (pedir explicitamente) |
| Motion graphics, vinhetas, banners animados (igreja) | **HyperFrames** (HTML/GSAP, render via Playwright) ou **Remotion** 4 + React + TS |
| Curta cinematográfico com clipes do Caio | Python + **ffmpeg** (montagem, LUT `.cube`, grão, halation), numpy/soundfile/Pillow via `uv run` |
| Stickman 2D | Remotion |
| Legendas | faster-whisper (medium int8) / Buzz |
| Separar voz de música | demucs / audio-separator |
| Download de referência/música autorizada | yt-dlp |

## Motor 3D V2 (VMC)
- Copiar projeto de um vídeo parecido para `E:\Redes\Formatos Virais\vmc_<tema>\3d\` (node_modules por junção).
- `src\timeline.js`: FPS 24, 11–15 planos ancorados nas falas (`falas.js` gerado por `falas_da_voz.py`), câmera `linha/orbita/camAt/cortes`, `corte:true` = fade 0,35 s, TEXTOS, EVENTOS de som, LOOPS, LEGENDA.destaques. `node src\timeline.js` → "Angulos OK"; `tsc --noEmit` limpo.
- Stills: `node render.mjs --stills <dir> <quadros>` → folha de contato antes de corrigir.
- Render: `cmd /c "start "" /low /wait /b node render.mjs --quadros <_trabalho\frames> --escala 1 --concorrencia 2"` (~1.400 quadros em 9–13 min). Corrigir só faixa de quadros.
- Montagem: `montar_final.py` (eventos → `pos.py` legenda/efeitos → `medir_volume.py` → `montar.py`) → reencode yuv420p tv.
- **Vagas de render:** `python -I "E:\Redes\Motor 3D\_render_vagas\render_vaga.py" pegar <pasta> --esperar 120` (código 1 = não renderizar), `renovar` a cada ~20 min, `soltar` no fim/erro. Máx. 2 renders no PC.

## Blender
- `blender.exe -b -t 8 -P cena.py -- --out --res --samples --fps --rt --frames a b`, prioridade baixa, um por vez.
- EEVEE AgX High Contrast (VMC) ou Cycles low poly (série bíblica). Pose por quadro em `aplicar(f)`, sem keyframes.
- Armadilhas: `view_layer.update()` antes de ler `matrix_world`; booleana EXACT por quadro = lentíssimo (usar geometria direta); emissão forte no AgX fica rosada; fresta preta na borda do corte; etiqueta espelhada; textura sem `advance()`; aplicar Decimate e persistent data antes do render.
- Estilo antigo de referência: 1440×2560, Eevee, 24 fps, lente 30 mm.

## Modal (GPU na nuvem)
- **Só com "aprovo" do Caio e teto por vídeo.** Teto mensal **US$ 29**. Padrão é render local.
- Antes: `python -I C:\Users\Usuario\.claude\modal_trava.py --estimativa <US$>` → LIBERADO; entre blocos rodar sem estimativa; BLOQUEADO = parar e avisar.
- `MODAL_GPUS=5 modal run modal_cena.py --ini 1 --fim N --pedaco 50 --res "1080 1920" --samples 48 --fps 24`, GPU L4/T4. Informar custo antes/depois (caverna final ≈ US$ 0,65; alvo ≤ US$ 2/vídeo).
- Sessão filha não dispara Modal só com autorização do coordenador.

## Ambiente
- **PC Windows:** produção VMC, fila e postagem (IG/FB/YT por API oficial; TikTok manual/navegador).
- **Mac:** igreja e organização; no Mac só se lê dados das redes, não se posta.
- Instalados no Mac: HyperFrames, Blender, FFmpeg, Buzz, ComfyUI, MoneyPrinterTurbo.
- Skills irmãs que podem existir no projeto: `design-motion`, `video-shotcraft`, `cinematic-film`, `motion-doctrine`, `design-tokens`, skills de copy/hook viral.
- Clipes de IA (Veo/Flow, nano-banana, Gemini) são gerados pelo Caio; pedir quando precisar.
