# Análise de qualidade — o olhar do designer sênior

A skill é executora **e** analista de qualidade. Antes de entregar, revise a peça como um designer experiente em Photoshop revisaria o trabalho de um estagiário. Isso vale para peças que você gerou e para artes que o usuário trouxer para avaliar.

## 1. Sinais de arte amadora (procurar e corrigir)
| Sinal | Por que fica amador | Correção |
|---|---|---|
| Fundo chapado (uma cor só, sem profundidade) | Parece slide de PowerPoint | Gradiente sutil + luz (glow) atrás do assunto + textura/grão + vinheta; ou elemento do acervo PSD |
| Recorte de rosto/corpo brusco, serrilhado ou com halo branco | Denuncia "remove.bg e colou" | Bordas suavizadas (feather 2–6 px), base da foto se dissolvendo no fundo (fade inferior), remover halo, luz de recorte (rim light) na cor da paleta |
| Foto com cor diferente do banner | Foto "flutuando" | Color grading: leve camada da cor da paleta sobre a foto (overlay/soft light 10–25%) e sombra de contato |
| Tipografia com muitas fontes, sombras pesadas, contornos | Visual datado | Máx. 2 famílias; hierarquia por peso/tamanho, não por efeitos |
| Elementos colados sem integração (PNG de fogo, luz, etc.) | Não compartilham luz e cor | Modo de mesclagem (screen/overlay), recolorir para a paleta, reduzir opacidade |
| Tudo do mesmo tamanho | Sem hierarquia | Título 3–5× maior que as infos |
| Margens irregulares / coisas encostando na borda | Descuido | Grid e zona segura (`formatos.md`) |
| Excesso de informação | Ilegível | Cortar ou mover para legenda do post |

## 1b. Checklist de informação (onde o acervo mais erra)
Os erros reais encontrados no acervo estavam em texto secundário — selos, versículos, chaves PIX — não no título. Confira **cada item, letra a letra**:
- [ ] Ortografia de todo texto, inclusive selos ("INSCRIÇÕES", "oftalmológicas", "feminino") e nomes próprios (conferir com o nome do arquivo em `01. Pregadores`).
- [ ] **Referência bíblica existe**: livro, capítulo e versículo dentro do limite (ex.: Provérbios 19 tem 29 versículos → "19:40" é impossível). Se o texto foi citado, confira que é desse versículo.
- [ ] Data ↔ dia da semana (o render calcula) e datas de séries mensais batendo com o calendário do mês.
- [ ] Horário no padrão da casa (19H30, 09H00) e igual em todos os formatos.
- [ ] Valores (R$), chave PIX/CNPJ com pontuação correta (00.000.000/0000-00) e conferidos com a fonte.
- [ ] Endereço igual ao de `identidade.md`.
- [ ] Nome da campanha igual em todas as peças e no nome do arquivo.
- [ ] Marca não duplicada (nome escrito + logo com nome na mesma peça).

## 2. Análise da foto inserida
Rode `python3 scripts/analisar_foto.py <foto>` e complemente olhando a imagem. Avalie:
- **Resolução**: lado maior ≥ 1500 px (≥ 2000 px para LED). Abaixo disso: pedir outra foto (ou outra versão `Nome 0/1/2` do banco).
- **Recorte de verdade**: foto "recortada" sobre fundo branco/cor única não é recorte — o script avisa (`Fundo: … chapado`); remover o fundo antes (parceira Canva `remove-background`, ver skills-parceiras.md).
- **Resíduos e enquadramento**: pedaços soltos (chão, reflexo, sombra), pessoa ocupando < 30% do arquivo, corte reto na base sem fade — o script avisa; olhe também os pés/base, onde ficam os resíduos que encostam no corpo.
- **Exposição**: rosto nem estourado nem escuro; histograma sem cortes grandes.
- **Nitidez**: olhos em foco; sem desfoque de movimento.
- **Ruído/compressão**: sem blocos de JPEG ou granulado de foto noturna de celular.
- **Cor/pele**: pele natural (sem tom esverdeado/alaranjado demais); balanço de branco coerente.
- **Tratamento**: natural — sem "pele de plástico", filtro de beleza exagerado, saturação forçada.
- **Recorte (se PNG transparente)**: borda suave, sem cabelo "cortado a faca", sem halo.
- **Enquadramento**: cabeça e ombros inteiros; não cortar na altura das articulações (pescoço, cotovelo).

Classifique a foto: ✅ pronta | ⚠️ usável com ajustes (diga quais) | ❌ trocar (diga por quê e que tipo de foto pedir).

## 3. O "padrão bom" — nota de qualidade
Pontue de 0 a 10 cada critério e mostre a tabela ao usuário:

| Critério | O que verificar |
|---|---|
| Informações sincronizadas | Data, dia da semana, horário, local, nomes e títulos idênticos ao briefing, iguais em TODOS os formatos |
| Logo | Regras de `logo.md` (presente, sem escrita, tingida, posição) |
| Fidelidade à inspiração | **Detalhes medidos**: tons (hex da `ficha_inspiracao.py`), TODOS os elementos do inventário, proporções em % (título, bloco, cabeça, linhas, tracking). `comparar_inspiracao.py` = "FIEL ✅" e lado a lado conferido. Sem isso, nota máx. 6. Muda só o conteúdo (textos, pessoa, marca) — nunca copiar marca/foto de outra igreja |
| Harmonia de tons | Paleta coesa; foto e elementos com grading da paleta; contraste ok (`contraste.py`) |
| Acabamento (anti-amador) | Nenhum item da tabela 1 presente |
| Foto | Classificação da seção 2 |
| Hierarquia e legibilidade | Leitura em 3 segundos: o quê → quem → quando |
| Adaptação de formatos | Redes sociais (stories + feed) e Igreja (LED) coerentes entre si; toda informação dentro da margem segura de cada formato (`formatos.md`); LED legível à distância e sem endereço. Aviso "fora da margem segura" = nota máx. 5 |

**Aprovação**: média ≥ 8 **e** nenhum critério < 7 **e** "Informações sincronizadas" = 10. Abaixo disso, corrija e reavalie antes de entregar (ou entregue explicando o que falta e o que precisa do usuário).

## 4. Como reportar
Formato curto:
```
Nota: 8,6 ✅ aprovado
- Informações: 10 | Logo: 9 | Inspiração: 8 | Harmonia: 9 | Acabamento: 8 | Foto: 7 ⚠️ | Hierarquia: 9 | Formatos: 9
Ajustes feitos: suavizei o recorte (feather 4px), apliquei grading laranja 15% na foto.
Atenção: foto com 1.280 px — no LED pode perder nitidez. Ideal pedir uma foto maior.
```
