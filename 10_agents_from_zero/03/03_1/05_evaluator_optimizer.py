from ollama_utils import ask


MAX_RODADAS = 3


def foi_aprovado(avaliacao: str) -> bool:
    primeira_linha = avaliacao.strip().splitlines()[0].upper()

    return primeira_linha.startswith("APROVADO")


def main():
    pedido = input("Digite o pedido: ")

    print("\n[1/3] Gerador criando primeira versão...")

    texto = ask(
        f"""
Crie uma primeira versão para o pedido abaixo.

PEDIDO:
{pedido}
"""
    )

    for rodada in range(1, MAX_RODADAS + 1):
        print(f"\n[2/3] Avaliador analisando rodada {rodada}...")

        avaliacao = ask(
            f"""
Avalie o texto abaixo em relação ao pedido.

Na primeira linha, escreva obrigatoriamente:

APROVADO

ou:

REVISAR

Depois da primeira linha, explique sua avaliação.

Verifique:

- clareza;
- completude;
- precisão;
- atendimento ao pedido.

PEDIDO:
{pedido}

TEXTO:
{texto}
"""
        )

        print("\n--- AVALIAÇÃO ---")
        print(avaliacao)

        if foi_aprovado(avaliacao):
            print("\nTexto aprovado.")
            break

        if rodada == MAX_RODADAS:
            print("\nLimite de rodadas alcançado.")
            break

        print("\n[3/3] Optimizer corrigindo o texto...")

        texto = ask(
            f"""
Melhore o texto com base na avaliação recebida.

PEDIDO:
{pedido}

TEXTO ATUAL:
{texto}

AVALIAÇÃO:
{avaliacao}

Retorne somente a nova versão melhorada.
"""
        )

        print("\n--- NOVA VERSÃO ---")
        print(texto)

    print("\n--- RESULTADO FINAL ---")
    print(texto)


if __name__ == "__main__":
    main()