# Evaluating answer quality

Use a small set of questions with known answers from sample PDFs before changing chunking, retrieval, or prompts.

## What to record

- Whether the retrieved passages contain the answer (retrieval hit).
- Whether the final answer is supported by those passages (faithfulness).
- Whether sources are shown so a reader can verify the answer.
- Response time for indexing and for each question.

## Question types to include

1. Direct fact lookup.
2. Questions needing two passages combined.
3. Questions the document cannot answer, where the bot should say so.
4. Ambiguous questions that need clarification.

## Changing one thing at a time

Tune chunk size, overlap, number of retrieved passages, and prompt wording separately, rerunning the same question set after each change so improvements are attributable.
