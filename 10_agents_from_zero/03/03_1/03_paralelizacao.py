import asyncio

from ollama_utils import ask


async def executar_analise(nome: str, prompt: str):
    print(f"{nome} começou...", flush=True)

    resposta = await asyncio.to_thread(ask, prompt)

    print(f"{nome} terminou.", flush=True)

    return nome, resposta


async def main():
    pergunta = input("Digite a pergunta: ")

    prompts = [
        (
            "Análise objetiva",
            f"""
Responda objetivamente à pergunta.

PERGUNTA:
{pergunta}
""",
        ),
        (
            "Análise crítica",
            f"""
Responda à pergunta procurando limitações,
ambiguidades e possíveis problemas.

PERGUNTA:
{pergunta}
""",
        ),
        (
            "Análise prática",
            f"""
Responda à pergunta usando exemplos práticos.

PERGUNTA:
{pergunta}
""",
        ),
    ]

    print("\n[1/2] Executando três análises em paralelo...\n")

    resultados = await asyncio.gather(
        *[
            executar_analise(nome, prompt)
            for nome, prompt in prompts
        ]
    )

    texto_analises = "\n\n".join(
        f"{nome}:\n{resposta}"
        for nome, resposta in resultados
    )

    print("\n[2/2] Agregando as análises...")

    resposta_final = ask(
        f"""
Combine as três análises abaixo em uma resposta final.

Remova repetições.
Preserve informações importantes.
Se houver discordâncias, explique-as.

ANÁLISES:

{texto_analises}

Produza uma resposta final clara para a pergunta:
{pergunta}
"""
    )

    print("\n--- RESPOSTA FINAL ---")
    print(resposta_final)


if __name__ == "__main__":
    asyncio.run(main())