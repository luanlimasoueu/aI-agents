import ollama


MODEL = "qwen2.5-coder:7b"


def ask(
    prompt: str,
    model: str = MODEL,
    num_predict: int = 512,
) -> str:
    resposta = ollama.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        options={
            "num_predict": num_predict,
            "temperature": 0.2,
        },
    )

    try:
        return resposta.message.content.strip()
    except AttributeError:
        return resposta["message"]["content"].strip()