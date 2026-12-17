from mlx_lm import load, generate


MODEL_PATH = "Qwen/Qwen3-4B-MLX-4bit"


print("Loading MIKE local brain...")
model, tokenizer = load(MODEL_PATH)
print("MIKE local brain loaded.")


def ask_local_mike(prompt):
    response = generate(
        model,
        tokenizer,
        prompt=prompt,
        max_tokens=300,
    )

    return response


if __name__ == "__main__":
    print("\nMIKE LOCAL BRAIN TEST")
    print("-" * 40)

    question = input("YOU: ").strip()

    if question:
        answer = ask_local_mike(question)
        print(f"\nMIKE: {answer}")
