# Aprendizados (memória da skill)

Leia antes de cada pedido. Estas regras valem MAIS que os defaults dos outros arquivos.
Formato: `- AAAA-MM-DD | ministério/tipo | o que aprendemos | regra prática`

## Preferências gerais
- (vazio — preencha conforme a equipe for corrigindo)

## Por ministério
- (vazio)

## Erros que já aconteceram (não repetir)
- (vazio)
- 2026-12-03 | acervo/QA | Erros publicados estavam em texto secundário: selo "INCRIÇÕES", "Provérbios 19:40", CNPJ sem pontuação | conferir selos, versículos (limite do capítulo) e PIX letra a letra — qualidade.md §1b
- 2026-12-03 | acervo/fotos | Banco de pregadores tem fotos "recortadas" em fundo branco, baixa resolução e resíduo de chão | sempre rodar analisar_foto.py --led e escolher a melhor versão `Nome 0/1/2`
- 2026-12-03 | identidade | Logo oficial do símbolo está em 02. Logos/Ministério do Amor (SYMBOL-DARK/LIGHT) | usar assets/marca/logo-simbolo.png (default do render)
- 2026-12-03 | identidade | o responsável pela comunicação: "Não utilizar Ministério do Amor, sempre usar Cidade do Amor" | regra fixa 7 no SKILL.md; render.mjs bloqueia o nome antigo
- 2026-12-03 | identidade | o responsável pela comunicação: também vale "Igreja Cidade do Amor" | regra 7 aceita as duas formas
- 2026-12-03 | inspiração | o responsável pela comunicação: "a skill precisa ser mais fiel aos detalhes da inspiração — elementos, tons, proporções". A v2 do editorial interpretou: fundo preto (ref. palco oliva), laranja #F2552C (ref. #D44823), bloco 2× maior, fonte menos condensada, datas sem mono, grade em outras posições | regra 8 + references/fidelidade.md + ficha_inspiracao.py/comparar_inspiracao.py; v3 medida deu ΔE 6,9 e mapa de luz 11,8
- 2026-12-03 | processo | o responsável pela comunicação: "Não precisa gerar os 3 layouts toda vez, primeiro um formato feed, e após aprovado os outros formatos" | render.mjs gera só o feed por padrão; `--todos` depois da aprovação (SKILL.md regra 6 e passo 7.2)
- 2026-12-03 | percepção | o responsável pela comunicação: "os detalhes que fazem diferença — tons, elementos, proporção da inspiração — isso é fundamental" | seção "O que separa uma peça profissional…" no topo do SKILL.md; fidelidade medida vira critério com nota máx. 6 sem "FIEL ✅"
- 2026-12-03 | tipografia | o responsável pela comunicação pediu "fonte com mais presença, mais próxima da inspiração". League Gothic tinha a proporção certa, mas era leve (tinta 0,60 × 0,69) | medir proporção E peso (fidelidade.md); teste lado a lado de 3 caminhos com a mesma largura-alvo
- 2026-12-03 | paleta | o responsável pela comunicação escolheu a paleta C Marrom (café #22170F, caramelo #C98A4E, mel #EDB57E, creme #F3E4D0) para o Culto de Celebração | integra melhor a pele quente da foto
- 2026-12-03 | processo | Pedido do responsável pela comunicação: a skill deve consultar as outras skills/ferramentas de design e trabalhar em conjunto | seguir skills-parceiras.md no passo 0 e na revisão

