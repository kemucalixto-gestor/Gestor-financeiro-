# Como propor paletas

Cada paleta tem 5 cores com papéis fixos:
1. **fundo** — cor dominante (60%)
2. **superficie** — variação do fundo para blocos/formas (30%)
3. **destaque** — cor de impacto para título ou faixa (10%)
4. **texto** — cor do texto principal
5. **apoio** — detalhes, linhas, ícones

Método:
- Proponha 3–4: (a) padrão do ministério, (b) derivada da inspiração, (c) contraste/ousada, (d) opcional sazonal (Natal, Páscoa, aniversário da igreja).
- Rode `python3 scripts/contraste.py "#fundo" "#texto"` — texto ≥ 4.5:1; título grande ≥ 3:1. Se falhar, ajuste luminosidade, não troque a ideia.
- LED: evite fundos 100% brancos (ofuscam) e pretos com texto fino; prefira fundos escuros com texto claro e grosso.
- Nomeie com algo evocativo ("Brasa e Cinza", "Aurora") + uma frase de clima.

Formato de saída:
| Paleta | Cores | Clima | Contraste |
|---|---|---|---|
| Brasa e Cinza | #1C1C1E #2C2C2E #FF6B2C #F5F1EA #8E8E93 | Intenso, jovem | 15.2:1 ✅ |
