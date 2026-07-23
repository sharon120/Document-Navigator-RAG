import re


def generate_answer(question, results):
    if not results:
        return "No relevant information found.", ""

    best = results[0]
    text = best["text"]
    q = question.lower()

    if "payment method" in q:
        match = re.search(
            r"Accepted payment methods include (.+?)\.",
            text,
            re.IGNORECASE
        )

        if match:
            methods = [x.strip() for x in match.group(1).split(",")]
            answer = "Two available payment methods are:\n\n"

            for method in methods[:2]:
                answer += f"• {method}\n"

            citation = f"[{best['filename']}:{best['page']}]"
            return answer, citation

    citation = f"[{best['filename']}:{best['page']}]"
    return text, citation