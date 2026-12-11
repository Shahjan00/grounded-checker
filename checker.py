import argparse
import re


NUMBER = r"(?:(?<!\w)[+-])?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
NEGATIONS = {"not", "never", "no"}


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n\s*\n", text.strip())
    return [part.strip() for part in parts if part.strip()]


def numbers(text):
    return {number.replace(",", "") for number in re.findall(NUMBER, text)}


def words(text):
    tokens = re.findall(rf"{NUMBER}|[^\W\d_]+", text.casefold())
    return {token.replace(",", "") for token in tokens}


def check(reference, answer):
    reference_sentences = [(sentence, words(sentence)) for sentence in sentences(reference)]
    results = []

    for claim in sentences(answer):
        claim_words = words(claim)
        evidence = None
        evidence_words = set()
        best_overlap = 0

        for sentence, sentence_words in reference_sentences:
            overlap = len(claim_words & sentence_words) / max(1, len(claim_words))
            if evidence is None or overlap > best_overlap:
                evidence = sentence
                evidence_words = sentence_words
                best_overlap = overlap

        missing_numbers = numbers(claim) - numbers(evidence or "")
        missing_negations = NEGATIONS & (claim_words - evidence_words)
        if missing_numbers or missing_negations or best_overlap < 0.5:
            verdict = "unsupported"
        elif best_overlap < 0.8:
            verdict = "partly supported"
        else:
            verdict = "supported"

        results.append({"claim": claim, "verdict": verdict, "evidence": evidence})

    return results


def show_results(reference, answer):
    for result in check(reference, answer):
        print(f"Claim: {result['claim']}")
        print(f"Verdict: {result['verdict']}")
        print(f"Evidence: {result['evidence'] or 'No reference sentence'}")
        print()


def main():
    parser = argparse.ArgumentParser(description="Check an AI answer against reference text.")
    parser.add_argument("reference", nargs="?", help="reference text")
    parser.add_argument("answer", nargs="?", help="AI answer")
    args = parser.parse_args()

    if args.reference is None:
        from examples import EXAMPLES

        for reference, answer, _ in EXAMPLES.values():
            show_results(reference, answer)
    elif args.answer is None:
        parser.error("provide both reference text and an AI answer")
    else:
        show_results(args.reference, args.answer)


if __name__ == "__main__":
    main()
