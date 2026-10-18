import asyncio

from ollama_utils import ask


def criar_tarefas(pedido: str) -> list[str]:
    resposta = ask(
        f"""
Você é um orquestrador.

Divida o pedido abaixo em exatamente três tarefas independentes.

Retorne somente três linhas.
Cada linha deve começar com "-".

PEDIDO:
{pedido}
"""
    )

    tarefas = []

    for linha in resposta.splitlines():
        linha = linha.strip()

        if linha.startswith("-"):
            tarefas.append(linha[1:].strip())

    if len(tarefas) < 3:
        tarefas = [
            f"Identifique os conceitos principais sobre: {pedido}",
            f"Apresente exemplos práticos sobre: {pedido}",
            f"Analise limitações e cuidados sobre: {pedido}",
        ]

    return tarefas[:3]


async def executar_worker(numero: int, tarefa: str):
    print(f"Worker {numero} começou: {tarefa}", flush=True)

    resposta = await asyncio.to_thread(
        ask,
        f"""
Você é um worker especializado.

Execute a tarefa abaixo de forma objetiva:

TAREFA:
{tarefa}
""",
    )

    print(f"Worker {numero} terminou.", flush=True)

    return f"WORKER {numero}:\n{resposta}"


async def main():
    pedido = input("Digite o pedido: ")

    print("\n[1/3] Orquestrador dividindo a tarefa...")

    tarefas = criar_tarefas(pedido)

    print("\n--- TAREFAS CRIADAS ---")

    for numero, tarefa in enumerate(tarefas, start=1):
        print(f"{numero}. {tarefa}")

    print("\n[2/3] Workers executando em paralelo...\n")

    resultados = await asyncio.gather(
        *[
            executar_worker(numero, tarefa)
            for numero, tarefa in enumerate(tarefas, start=1)
        ]
    )

    resultados_workers = "\n\n".join(resultados)

    print("\n[3/3] Orquestrador agregando resultados...")

    resposta_final = ask(
        f"""
Você é o orquestrador final.

Combine os resultados dos workers em uma resposta única.

PEDIDO ORIGINAL:
{pedido}

RESULTADOS DOS WORKERS:
{resultados_workers}

Produza uma resposta clara, organizada e sem repetições.
"""
    )

    print("\n--- RESPOSTA FINAL ---")
    print(resposta_final)


if __name__ == "__main__":
    asyncio.run(main())