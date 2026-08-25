# Atividade B2 — Playbook de Prompts

Código da atividade B2 do curso AI Engineer (YAITEC). Roda variações de prompt na API do Groq, valida cada resposta contra um schema e gera um relatório comparando o que funcionou e o que não fez diferença.

## O que o código faz

- Tarefa real: ler uma mensagem de chat e criar um ticket de suporte de TI.
- O modelo extrai 9 campos: `problema`, `descricao`, `time`, `urgencia`, `prioridade`, `objeto`, `canal`, `status`, `pediu_acao`.
- Roda 5 versões do prompt, cada uma 5 vezes:
  - **ingênuo** — sem instrução de formato
  - **instrução detalhada** — diz exatamente o que extrair e como responder
  - **few-shot** — mostra 2 exemplos do formato esperado
  - **saída estruturada** — exige JSON válido via `response_format`
  - **instrução no fim** — move a regra mais importante para o fim do prompt
- Valida cada resposta contra o schema (chaves e tipos corretos).
- Gera o relatório com a taxa de sucesso de cada variação e as saídas brutas.

Mensagem de exemplo: "o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?"

## Início rápido

1. Crie uma chave em https://console.groq.com/keys
2. Coloque no arquivo `.env`:
   ```
   GROQ_API_KEY=gsk_seu_token_aqui
   ```
3. Rode:
   ```
   python playbook_prompts.py
   ```

Para mudar quantas vezes roda cada prompt, edite `N = 5` no topo do arquivo.

## Saídas

- `report.md` — comparação com taxa de sucesso e detalhe por variação
- `outputs/results.json` — todas as respostas brutas da API

## Configuração

- `MODEL` — modelo do Groq usado (padrão: `openai/gpt-oss-20b`)
- `N` — número de repetições por variação
- `SCHEMA` — chaves e tipos esperados na resposta
