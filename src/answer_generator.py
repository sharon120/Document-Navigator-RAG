def generate_answer(results):
    """
    Generates an answer from the top retrieved chunk.
    """

    if not results:
        return "No relevant information found.", ""

    best = results[0]

    answer = best["text"]

    citation = f"[{best['filename']}:{best['page']}]"

    return answer, citation