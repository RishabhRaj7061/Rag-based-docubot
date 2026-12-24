# Evaluation

How to check DocuBot answer quality before and after changes.

## Build a question set

Pick a harmless sample PDF and write 15-20 questions with the page/chunk that should answer each one, plus a few questions the document cannot answer.

## Score each answer

- **Correctness**: does the answer match the source?
- **Citation**: does it point to the right page/chunk?
- **Refusal**: for unanswerable questions, does it admit missing information instead of inventing facts?
- **Completeness**: are key points from the source included?

## Regression check

Re-run the same set after chunking, embedding, or prompt changes and compare scores. Record the set, model, and date with each run.
