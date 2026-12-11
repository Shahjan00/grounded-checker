# Grounded Checker

Grounded Checker is a Python CLI that splits an AI answer into sentence claims and shows a verdict and the best matching reference sentence for each claim. It uses only the Python standard library.

- Run the demo with `python checker.py`.
- Run the tests with `python -m pytest -q`.

To check your own text, pass the quoted reference and the quoted answer as two arguments in that order.

## How verdicts work

1. Pick the reference sentence with the highest overlap in the claim’s unique words and numbers, ignoring case.
2. Mark the claim unsupported if it contains a number missing from the best evidence sentence.
3. Mark the claim unsupported if it uses `not`, `never`, or `no` and the best evidence sentence lacks that word.
4. Otherwise, use the overlap score. At least 80% is supported, 50% to under 80% is partly supported, and under 50% is unsupported.

## Examples

| Claim | Best evidence | Verdict |
| --- | --- | --- |
| Orders ship within 2 business days. | Orders ship within 2 business days. | Supported |
| Applicants must submit the form within 30 days of receiving the notice. | Applicants must submit the form within 14 days of receiving the notice. | Unsupported |
| Visitors can reserve a study room online and borrow laptops. | Visitors can reserve a study room online. | Partly supported |
| Visitors can NOT reserve a study room online. | Visitors can reserve a study room online. | Unsupported |

## Limitation

Word overlap can miss synonyms and changes in meaning.

## What I would change with more time

I would use embeddings to find relevant evidence, use an LLM judge to assess support, and measure accuracy on a labeled evaluation set.
