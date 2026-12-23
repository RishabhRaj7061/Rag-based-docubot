# Evaluating DocuBot Answers

A useful manual check before changing chunk size, overlap, or top-k:

1. Pick one PDF you know well.
2. Write 10 questions with known answers, including 2 questions the document cannot answer.
3. For each answer, record: correct, partly correct, wrong, or correctly refused.
4. When an answer is wrong, check retrieval first: was the right passage in the retrieved chunks?
5. Change one setting at a time and repeat the same questions.

This separates retrieval problems from generation problems and avoids tuning by gut feeling.
