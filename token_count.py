from pathlib import Path

prompt_dir = Path(
    "registry/prompts"
)

total_tokens = 0

for file in prompt_dir.glob("*.yaml"):

    text = file.read_text(
        encoding="utf-8"
    )

    tokens = len(
        text.split()
    )

    total_tokens += tokens

    print(
        file.name,
        tokens
    )

print()

print(
    "TOTAL TOKENS:",
    total_tokens
)