RBI Regulatory Intelligence Prompt Registry
Overview
This project implements a production-style Prompt Registry for RBI Regulatory Intelligence workflows.

To install run
pip install requirements.txt

The registry contains:

Query Classifier
Evidence Extractor v1
Evidence Extractor v2
Compliance Validator
Answer Generator
Models Evaluated
Qwen3-14B
DeepSeek-R1-Distill-Qwen-14B
GPT-OSS-20B
Repository Structure
registry/ schemas/ data/ evaluation/ models/

Evaluation
Run:

python evaluation/evaluate.py --model qwen3-14b --prompt-version 1.1.0

Token Count
Run:

python token_count.py

Golden Set
36 manually reviewed RBI cases.

Data Statement
No PII included. Only RBI public documents were used.
