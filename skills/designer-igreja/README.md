# designer-igreja (skill)

Skill de designer e analista de qualidade para os banners da **Igreja Cidade do Amor**.

- **Redes sociais:** feed 1080×1350 (gerado primeiro, para aprovação) e stories 1080×1920.
- **Igreja:** painel de LED 1920×1080.

Ponto de entrada: [`SKILL.md`](SKILL.md).
Render: `node scripts/render.mjs <dados.json> <saida> [--todos | --formatos stories,led]`.
O render precisa de Playwright com Chromium instalado.

## O que ficou fora do repositório (público)
- IDs das pastas do Google Drive, trocados por `<ID_DRIVE>`. Preencha localmente em `references/drive.md`.
- Imagens de inspiração de terceiros. Use `scripts/ficha_inspiracao.py` com a imagem local.
- Fotos de pregadores.
