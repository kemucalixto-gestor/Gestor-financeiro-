# Ferramentas — igreja

| Necessidade | Ferramenta |
|---|---|
| Motion graphics, vinhetas, banners animados, stories | **HyperFrames** (HTML/GSAP, render via Playwright) — Liderança, Amor News, Quarta Profética |
| Welcome/loop com tipografia e config central | **Remotion** 4 + React 19 + TypeScript (`@remotion/fonts`, `layout-utils`), config única de frases/cores/durações — `video/welcome_motion/` |
| Curta com clipes do Caio | Python + **ffmpeg** (`render_previa_video.py`, `render_previa_audio.py`, `montar_timeline_v2.py`), numpy, soundfile, Pillow via `uv run`; cor com LUT 3D própria (`grade.py`) |
| Banners, grão, nuvens provisórias | Python/PIL + numpy |
| Isolar voz de pregação/cantora | demucs / audio-separator |
| Baixar referência ou música autorizada | yt-dlp |
| Câmera lenta / upscale | interpolação ffmpeg; sugeridos RIFE e Real-ESRGAN |
| Vídeo bíblico 3D | **Blender 5.2 Cycles** low poly cinematográfico, relevo real (AWS Terrarium); overlays PIL + ffmpeg; Modal (L4/T4) só com aprovação, teto US$ 29/mês, alvo ≤ US$ 2/vídeo |

## Modos rápidos
`--rapido` (baixa resolução/fps), `--trecho` (só a faixa em revisão), `--so-audio` (trocar só a mix sem re-render de imagem).

## Clipes e imagens geradas por IA
- Gerados **pelo Caio** fora do Claude (Veo/Flow, nano-banana, Gemini) e entregues em pasta. Claude não gera vídeo de IA nem contrata serviço pago sem autorização.
- Quando ele disser "Não gerar novos vídeos com IA", trabalhar só com o material existente.
- Fotos tratadas no Photoshop podem vir dele.

## Skills irmãs (podem existir no projeto)
`design-motion` (fusão de 34 skills: motion.md, design.md, pecas-graficas.md), `video-shotcraft`, `cinematic-film`, `motion-doctrine`, `design-tokens`, `impeccable`, `animate`. Originais em `docs/skills_design_motion/`.

## Ambiente
Projetos da igreja ficam no **Mac** do Caio. Drive: "Vídeos Igreja Cidade do Amor". Logos: Drive "Ministério do Amor (Logos PNG)" → "Base".
