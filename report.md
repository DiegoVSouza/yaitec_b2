# Prompt comparison

Model: openai/gpt-oss-20b | 5 runs

| Variation | Success | Rate | Most common reason |
|---|---|---|---|
| 1_naive | 0/5 | 0% | json: Expecting value: line 1 column 1 (char 0) |
| 2_detailed | 5/5 | 100% | - |
| 3_fewshot | 5/5 | 100% | - |
| 4_structured | 5/5 | 100% | - |
| 5_instruction_end | 5/5 | 100% | - |

## Detail

### 1_naive
- [error] 1: json: Expecting value: line 1 column 1 (char 0) | **Ticket #**: 2026-08-25-001   **Title**: Site Down – Entire Team Blocked   **Created By**: Chat (Unidentified user)   **Created On**: 25 Aug 2026 14:32 UTC   **Status**: New   **Priority**: **P1 – Cr
- [error] 2: json: Expecting value: line 1 column 1 (char 0) | **Ticket de Suporte – Sistema de Gestão de Incidentes**  | Campo | Informação | |-------|------------| | **ID do Ticket** | 2026‑08‑25‑001 | | **Data/Hora de Criação** | 25/08/2026 14:32 | | **Solicit
- [error] 3: json: Expecting value: line 1 column 1 (char 0) | **Ticket de Suporte – Sistema de Gerenciamento de Incidentes**  | Campo | Informação | |-------|------------| | **Título** | Site em Down – Bloqueio Total da Equipe | | **Descrição** | O website (ambi
- [error] 4: json: Expecting value: line 1 column 1 (char 0) | **Ticket de Suporte – Sistema de Atendimento**  | Campo | Informação | |-------|------------| | **ID do Ticket** | 2026‑08‑25‑001 | | **Data de Criação** | 25/08/2026 14:32 | | **Solicitante** | Usuár
- [error] 5: json: Expecting value: line 1 column 1 (char 0) | **Ticket #2026-08-25-001**  **Subject:** 🚨 Site Inoperável – Bloqueio Total da Equipe (Urgente)  **Categoria:** Incidente – Disponibilidade do Sistema   **Prioridade:** Alta (P1 – Impacto Máximo)  **D

### 2_detailed
- [ok] 1: ok | {   "problema": "Site down",   "descricao": "Site não está funcionando, o time inteiro está bloqueado e precisa de correção imediata",   "time": "suporte",   "urgencia": "alta",   "prioridade": "alta"
- [ok] 2: ok | {"problema":"Site não funcionando","descricao":"Site fora do ar, bloqueando o time inteiro, solicita solução imediata.","time":"suporte","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"
- [ok] 3: ok | {"problema":"Site fora do ar","descricao":"Site não está funcionando, equipe bloqueada, solicita correção urgente.","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","s
- [ok] 4: ok | {"problema":"site fora do ar","descricao":"site não está funcionando, time inteiro bloqueado, pede arrumar agora","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","sta
- [ok] 5: ok | {"problema":"site não funcionando","descricao":"o site não está funcionando, o time inteiro está bloqueado, pede para arrumar agora","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site",

### 3_fewshot
- [ok] 1: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","status":"aberto"
- [ok] 2: ok | ```json {   "problema": "site fora do ar",   "descricao": "o site não ta funcionando, o time inteiro está bloqueado",   "time": "dev",   "urgencia": "alta",   "prioridade": "alta",   "objeto": "site",
- [ok] 3: ok | ```json {   "problema": "site fora do ar",   "descricao": "o site não ta funcionando, o time inteiro está bloqueado",   "time": "dev",   "urgencia": "alta",   "prioridade": "alta",   "objeto": "site",
- [ok] 4: ok | Ticket: {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site"
- [ok] 5: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"

### 4_structured
- [ok] 1: ok | {"problema":"site fora do ar","descricao":"o site não está funcionando e todo o time está bloqueado","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","status":"aberto"
- [ok] 2: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","status":"aberto"
- [ok] 3: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"
- [ok] 4: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"
- [ok] 5: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","status":"aberto"

### 5_instruction_end
- [ok] 1: ok | {"problema":"site fora do ar","descricao":"o site não está funcionando, o time inteiro está bloqueado","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal":"chat","status":"abert
- [ok] 2: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"
- [ok] 3: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"
- [ok] 4: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"
- [ok] 5: ok | {"problema":"site fora do ar","descricao":"o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?","time":"dev","urgencia":"alta","prioridade":"alta","objeto":"site","canal"