import json
import os
import re
from collections import Counter

from openai import OpenAI

MODEL = "openai/gpt-oss-20b"
N = 5

MESSAGE = "o site não ta funcionando, o time inteiro está bloqueado, consegue arrumar agora?"

SCHEMA = {
    "problema": str,
    "descricao": str,
    "time": str,
    "urgencia": str,
    "prioridade": str,
    "objeto": str,
    "canal": str,
    "status": str,
    "pediu_acao": bool,
}

EXAMPLES = (
    'Mensagem: "o site não está carregando para os nossos clientes"\n'
    'Ticket: {"problema": "site fora do ar", "descricao": "o site não está carregando para os nossos clientes", '
    '"time": "dev", "urgencia": "alta", "prioridade": "alta", "objeto": "site", '
    '"canal": "chat", "status": "aberto", "pediu_acao": true}\n'
    '\n'
    'Mensagem: "quando sobrar um tempo, dava para adicionar um botão de mensagem rápida no crm"\n'
    'Ticket: {"problema": "melhoria no crm", "descricao": "adicionar botão de mensagem rápida no crm", '
    '"time": "dev", "urgencia": "baixa", "prioridade": "baixa", "objeto": "crm", '
    '"canal": "chat", "status": "novo", "pediu_acao": true}\n'
)

SCHEMA_TXT = ('{"problema": "título", "descricao": "resumo", "time": "dev|suporte", '
              '"urgencia": "alta|media|baixa", "prioridade": "alta|media|baixa", '
              '"objeto": "site|pc|crm", "canal": "chat|email", "status": "aberto|novo", '
              '"pediu_acao": true|false}')

PROMPTS = {
    "1_naive": (
        "Leia esta mensagem de chat e crie um ticket de suporte a partir dela.\n\nMensagem:\n" + MESSAGE,
        False,
    ),
    "2_detailed": (
        "Desta mensagem de chat extraia: problema (título curto), descricao (resumo da mensagem), "
        "time (dev ou suporte), urgencia (alta, media ou baixa), prioridade (alta, media ou baixa), "
        "objeto (site, pc ou crm), canal (chat ou email), status (aberto ou novo), "
        "pediu_acao (true se pediu providência, false se não). "
        "Responda apenas com JSON, sem texto fora dele.\n\nMensagem:\n" + MESSAGE,
        False,
    ),
    "3_fewshot": (
        EXAMPLES + "\nAgora o seu caso:\nMensagem:\n" + MESSAGE + "\nTicket:",
        False,
    ),
    "4_structured": (
        EXAMPLES + f"\nSiga o schema JSON: {SCHEMA_TXT}\n\nAgora o seu caso:\nMensagem:\n" + MESSAGE + "\nTicket:",
        True,
    ),
    "5_instruction_end": (
        "Monte um ticket JSON com problema, descricao, time, urgencia, prioridade, objeto, "
        "canal, status e pediu_acao para esta mensagem.\n\n"
        + EXAMPLES + "\nMensagem:\n" + MESSAGE + "\n\nIMPORTANTE: responda apenas com o objeto JSON.",
        False,
    ),
}


def get_key():
    key = os.environ.get("GROQ_API_KEY")
    if key:
        return key
    if os.path.exists(".env"):
        for line in open(".env", encoding="utf-8"):
            if line.startswith("GROQ_API_KEY="):
                return line.strip().split("=", 1)[1]
    return None


def extract(text):
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[A-Za-z]*\n?", "", text)
        text = re.sub(r"\n?```$", "", text)
    i, j = text.find("{"), text.rfind("}")
    return text[i:j + 1] if i != -1 and j != -1 and j > i else text


def check(text):
    if not text:
        return False, "empty"
    try:
        data = json.loads(extract(text))
    except Exception as e:
        return False, f"json: {e}"
    if not isinstance(data, dict):
        return False, "not an object"
    for k in SCHEMA:
        if k not in data:
            return False, f"missing {k}"
        if not isinstance(data[k], SCHEMA[k]):
            return False, f"wrong type {k}"
    return True, "ok"


def main():
    key = get_key()
    if not key:
        print("Put GROQ_API_KEY in .env and run again.")
        return

    client = OpenAI(api_key=key, base_url="https://api.groq.com/openai/v1")
    report = []
    for name, (prompt, json_mode) in PROMPTS.items():
        print(f"running {name} {N}x...")
        results = []
        for i in range(N):
            try:
                kwargs = {"response_format": {"type": "json_object"}} if json_mode else {}
                output = client.chat.completions.create(
                    model=MODEL,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                    **kwargs,
                ).choices[0].message.content
                ok, reason = check(output)
            except Exception as e:
                output = None
                ok, reason = False, f"error: {e}"
            results.append({"ok": ok, "reason": reason, "output": output})
            print(f"  {i + 1}: {reason}")
        report.append((name, results))

    lines = ["# Prompt comparison\n", f"Model: {MODEL} | {N} runs\n",
             "| Variation | Success | Rate | Most common reason |", "|---|---|---|---|"]
    for name, results in report:
        ok = sum(1 for r in results if r["ok"])
        reasons = [r["reason"] for r in results if not r["ok"]]
        common = Counter(reasons).most_common(1)[0][0] if reasons else "-"
        lines.append(f"| {name} | {ok}/{N} | {100 * ok / N:.0f}% | {common} |")

    lines.append("\n## Detail")
    for name, results in report:
        lines.append(f"\n### {name}")
        for i, r in enumerate(results, 1):
            s = (r["output"] or "").replace("\n", " ")[:200]
            lines.append(f"- [{'ok' if r['ok'] else 'error'}] {i}: {r['reason']} | {s}")

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/results.json", "w", encoding="utf-8") as f:
        json.dump({name: results for name, results in report}, f, ensure_ascii=False, indent=2, default=str)
    with open("report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("done -> report.md and outputs/results.json")


if __name__ == "__main__":
    main()
