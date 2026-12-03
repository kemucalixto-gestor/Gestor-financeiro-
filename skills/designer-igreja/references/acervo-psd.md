# Acervo de PSDs (3 anos de artes da igreja)

O Drive tem PSDs feitos ao longo de ~3 anos. São a maior vantagem da skill: elementos já aprovados, no estilo da casa.

## Estrutura sugerida no Drive
```
Comunicação/
  PSDs/AAAA/<evento>.psd          ← originais (não alterar)
  Elementos/                      ← camadas extraídas e reaproveitáveis
    texturas/ luzes/ fogo/ fumaca/ formas/ molduras/ particulas/ tipografia/
  acervo/catalogo.json            ← índice (gerado pela skill)
```

## Como usar
1. **Catalogar (uma vez e depois incremental)**: baixar o PSD, rodar `python3 scripts/psd_extrair.py <arquivo.psd> --listar` para ver as camadas, e `--exportar <pasta>` para extrair as camadas úteis como PNG transparente. Registrar cada elemento no `catalogo.json`:
   `{ "arquivo": "luzes/raio-dourado-01.png", "origem": "PSDs/2025/conferencia-mulheres.psd", "tipo": "luz", "tags": ["dourado","quente","diagonal"], "ministerio": "Mulheres" }`
2. **Reutilizar**: escolher elementos pelo tipo/tags que combinam com a inspiração.
3. **Recolorir para a paleta da peça**: `python3 scripts/recolorir.py <elemento.png> <saida.png> "#escuro" "#claro"` (mapa de gradiente: mantém luz e textura, troca as cores). Assim o mesmo elemento serve para Jovens em laranja e Mulheres em terracota.
4. **Integrar**: no modelo, elementos entram como camadas com modo de mesclagem (`screen` para luzes/fogo, `overlay`/`soft-light` para texturas, `normal` para formas), via campo `elementos` do JSON de dados.

## Cuidados
- Nunca reaproveitar fotos de pessoas de PSDs antigos como se fossem de outro evento.
- PSDs com fontes não instaladas: a extração de camadas de texto vira imagem — prefira reescrever o texto.
- Elementos de banco de imagem dentro dos PSDs mantêm a licença original.
