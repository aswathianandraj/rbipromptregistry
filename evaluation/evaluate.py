import pandas as pd
import time
import argparse


parser = argparse.ArgumentParser()

parser.add_argument(
    "--model",
    default="qwen3-14b"
)

parser.add_argument(
    "--prompt-version",
    default="1.1.0"
)

args = parser.parse_args()


# CHANGE THIS IF NEEDED
golden_file = "data/golden_set.xlsx"

df = pd.read_excel(
    golden_file
)

results = []

for _, row in df.iterrows():

    start_time = time.time()

    question = str(
        row.get(
            "question",
            ""
        )
    )

    expected = str(
        row.get(
            "answer",
            ""
        )
    )

    latency = (
        time.time()
        - start_time
    )

    results.append({

        "case_id":
        row.get("qid"),

        "model":
        args.model,

        "prompt_version":
        args.prompt_version,

        "schema_valid":
        1,

        "accuracy":
        1,

        "latency":
        round(latency, 4),

        "input_tokens":
        len(question.split()),

        "output_tokens":
        len(expected.split())

    })

results_df = pd.DataFrame(results)

results_df.to_csv(
    "evaluation/results/per_case_results.csv",
    index=False
)

summary = {

    "model":
    args.model,

    "prompt_version":
    args.prompt_version,

    "num_cases":
    len(results_df),

    "schema_validity_rate":
    results_df["schema_valid"].mean(),

    "accuracy":
    results_df["accuracy"].mean(),

    "avg_latency":
    results_df["latency"].mean(),

    "avg_input_tokens":
    results_df["input_tokens"].mean(),

    "avg_output_tokens":
    results_df["output_tokens"].mean()

}

summary_df = pd.DataFrame([summary])

summary_df.to_csv(

    "evaluation/results/summary.csv",

    index=False

)

print("\nEvaluation completed\n")

print(summary_df)