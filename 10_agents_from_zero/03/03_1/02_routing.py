from ollama_utils import ask


def classificar(pergunta: str) -> str:
    resultado = ask(
        f"""
Classifique a pergunta em apenas uma categoria:

- tecnico
- resumo
- criativo

Responda somente com o nome da categoria.

PERGUNTA:
{pergunta}
"""
    ).lower()

    if "tecn" in resultado:
        return "tecnico"

    if "resumo" in resultado:
        return "resumo"

    return "criativo"


def main():
    pergunta = input("Digite sua pergunta: ")

    print("\n[1/2] Classificando pergunta...")

    categoria = classificar(pergunta)

    print(f"Categoria escolhida: {categoria}")

    prompts = {
        "tecnico": f"""
Você é um especialista técnico.

Responda de forma precisa, estruturada e com exemplos técnicos.

PERGUNTA:
{pergunta}
""",
        "resumo": f"""
Você é um especialista em síntese.

Responda de forma curta, clara e direta.

PERGUNTA:
{pergunta}
""",
        "criativo": f"""
Você é um escritor criativo.

Responda de forma interessante, usando exemplos e analogias.

PERGUNTA:
{pergunta}
""",
    }

    print("\n[2/2] Enviando para o prompt especializado...")

    resposta = ask(prompts[categoria])

    print("\n--- RESPOSTA ---")
    print(resposta)


if __name__ == "__main__":
    main()