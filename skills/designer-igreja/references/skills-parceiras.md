# Trabalho em conjunto com outras skills e ferramentas

Regra: **antes de montar e antes de dar a nota final, consulte as outras skills e ferramentas de design disponíveis na sessão** e use o que elas fazem melhor. A designer-igreja continua dona das regras fixas (logo, informação correta, nada amador, nota de qualidade); as parceiras entram como especialistas.

## 1. Descobrir quem está disponível (toda vez — muda de sessão para sessão)
1. Leia a lista de skills disponíveis na sessão e procure por nomes/descrições com: design, banner, arte, poster, flyer, brand, marca, identidade, canvas, imagem, foto, vídeo, motion, tipografia, cor, paleta, Canva, Figma, Photoshop, social media.
2. Veja também as ferramentas (MCP) carregadas ou carregáveis: Canva, Figma, Google Drive, geração de imagem, remoção de fundo, vídeo.
3. Para cada parceira encontrada, leia o SKILL.md dela (só a parte relevante) e anote numa linha: *o que ela faz melhor que nós* e *em que etapa entra*.
4. Se não houver nenhuma, siga sozinha — mas diga no relatório final que nenhuma parceira estava disponível.

## 2. Em que etapa cada tipo de parceira entra
| Etapa da designer-igreja | Parceira típica | O que pedir a ela |
|---|---|---|
| 2. Foto do ministrante | Canva `remove-background`; qualquer skill de retoque/recorte | Remover fundo de foto sem recorte (ex.: pregador em fundo branco) e devolver PNG transparente; depois rodar `analisar_foto.py` de novo |
| 3. Inspiração | `deep-research`, navegador (`dev-browser`, `chrome-browser`) | Achar referências novas e elementos faltantes com licença clara; ler o Pinterest quando a rede da sessão permitir |
| 4. Acervo/PSD | Canva `separate-image-layers` | Separar camadas de uma arte final (PNG) quando o PSD é grande demais para abrir — vira "PSD reverso" para extrair fundo/elementos |
| 5. Paletas / identidade | skills de marca/brand guidelines | Conferir se a paleta proposta respeita a identidade documentada |
| 7. Montagem | Canva (modelos, brand kit), Figma (`figma-use`, `generate_image`, `generate_vector_illustration`) | Elementos vetoriais (ícones, formas, ornamentos), texturas geradas **sem texto e sem rosto**, versão editável para a equipe |
| 8. Qualidade | `artifact-emulator` ou screenshot do navegador; qualquer skill de revisão de design | Segunda opinião sobre composição; ver a peça como o usuário verá |
| 9. Vídeo | Canva `create-video` / guia de produção de vídeo; Figma `export_video` | Animar a arte aprovada (10–15 s) |
| Entrega | `google-workspace` / Drive | Salvar no Drive na convenção de nomes da igreja |

## 3. Como consultar (protocolo curto)
- **Pergunte com contexto**: mande à parceira o briefing resumido, a paleta (HEX), o formato e o que precisa — nunca "faça um banner".
- **Uma tarefa por parceira**: recorte, camadas, vetor, vídeo. A composição final e a nota ficam aqui.
- **Volte sempre para a régua**: tudo que vier de fora passa pelas regras fixas e pela nota de qualidade (`qualidade.md`). Gerador de imagem nunca escreve texto nem cria rosto de preletor.
- **Peça melhoria, não só execução**: ao final, pergunte às parceiras de design/revisão "o que você mudaria nesta peça?" e avalie as sugestões. Aceite o que melhora nota; registre o porquê do que recusar.

## 4. Registrar
Toda contribuição útil de uma parceira vira linha em `aprendizados.md`:
`- AAAA-MM-DD | parceira:<nome> | o que ela resolveu | quando chamar de novo`
Assim a skill aprende quem chamar para quê.
