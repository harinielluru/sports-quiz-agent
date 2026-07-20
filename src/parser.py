import re


def format_quiz(text):
    """
    Converts Gemini response into cleaner markdown.
    """

    text = re.sub(r"\*\*", "", text)

    text = text.replace("Question:", "## Question")
    text = text.replace("Options:", "")
    text = text.replace("Correct Answer:", "✅ Correct Answer:")
    text = text.replace("Explanation:", "📖 Explanation:")

    return text