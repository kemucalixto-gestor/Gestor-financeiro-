# Regra fixa: logo da igreja

Toda peça leva a logo. Sem exceção.

## Como a logo entra
- **Só o símbolo, sem escrita.** Nunca usar a versão com nome/lettering nos banners.
- **Tingida com os tons predominantes do banner.** A logo não entra na cor institucional "crua": ela recebe a cor (ou um degradê suave) da paleta da peça — normalmente `destaque` → `apoio`, ou `texto` com 85–90% de opacidade quando o banner já tem muito destaque. Objetivo: parecer que nasceu junto com a arte.
- **Minimalista e discreta.** Tamanho de referência: 7–10% da largura no feed/stories, 6–8% da altura no LED. Sem caixa, sem borda, sem sombra pesada (no máximo um brilho sutil para descolar do fundo).

## Onde posicionar (ordem de preferência)
1. **Inferior centralizada** — padrão para feed e stories, sempre dentro da margem segura (stories: acima dos 340 px da base; feed: acima dos 64 px e a ≥ 100 px das laterais — ver `formatos.md`).
2. **Canto inferior direito** — quando a parte de baixo central está ocupada (ex.: foto do ministrante centralizada).
3. **Canto inferior esquerdo** — quando o texto está alinhado à esquerda e a foto à direita, e a logo "fecha" a coluna de texto.

Arquivo oficial já incluído: `assets/marca/logo-simbolo.png` (casa + coração + mão, do `APP-ADAMOR-LOGO-5-SYMBOL-DARK.png`). O render usa esse arquivo quando `logo_url` não é informado. Versão bicolor opcional: casa/mão no tom `texto` e `assets/marca/logo-simbolo-coracao.png` sobreposto no `destaque` — use quando a peça pede um ponto de cor (o coração vermelho é a assinatura do símbolo original).
Sub-ministério (AMA, Homens Fortes, WAKE, FLY, KIDS…): símbolo da igreja + símbolo da sub-marca lado a lado, mesma altura e mesma cor; AMA tem versão sem escrita em `02. Logos/AMA`.

No render: campo `logo_posicao` = `centro` | `direita` | `esquerda` (default `centro`). O arquivo de logo deve ser PNG/SVG **transparente, só o símbolo**; o modelo usa o formato dele como máscara e pinta com as cores da paleta.

## Checagem
- [ ] Logo presente
- [ ] Sem escrita
- [ ] Cor derivada da paleta da peça (não preto/branco "por padrão")
- [ ] Na base (centro) ou cantos inferiores, com respiro da borda (≥ 5%)
- [ ] Legível sem competir com o título
