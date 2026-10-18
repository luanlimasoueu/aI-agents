#pedido → gerar outline → validar outline → escrever texto

from ollama_utils import ask


def main():
    pedido = input("Digite o tema do texto: ")

    print("\n[1/3] Gerando outline...")

    outline = ask(
        f"""
Crie um outline para um texto sobre o tema abaixo.

Tema:
{pedido}

Produza:

1. Introdução
2. Três tópicos principais
3. Conclusão

Retorne apenas o outline.
"""
    )

    print("\n--- OUTLINE ---")
    print(outline)

    print("\n[2/3] Validando outline...")

    outline_validado = ask(
        f"""
Valide o outline abaixo.

Verifique:

- se ele está organizado;
- se responde ao tema;
- se possui uma sequência lógica;
- se falta algum tópico importante.

Depois, apresente uma versão corrigida.

Tema:
{pedido}

OUTLINE:
{outline}
"""
    )

    print("\n--- OUTLINE VALIDADO ---")
    print(outline_validado)

    print("\n[3/3] Escrevendo texto final...")

    texto = ask(
        f"""
Escreva um texto sobre o tema abaixo usando o outline validado.

O texto deve:

- ter introdução;
- desenvolver os tópicos;
- ter conclusão;
- ser claro;
- estar em português.

Tema:
{pedido}

OUTLINE VALIDADO:
{outline_validado}
"""
    )

    print("\n--- TEXTO FINAL ---")
    print(texto)


if __name__ == "__main__":
    main()