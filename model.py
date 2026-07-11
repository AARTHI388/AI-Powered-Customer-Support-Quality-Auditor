from textblob import TextBlob

polite_words = ["sorry", "please", "thank you", "thanks", "assist", "help"]
resolution_words = ["resolved", "fixed", "done", "completed", "working"]


def politeness_score(text: str) -> int:
    score = 0
    for w in polite_words:
        if w in text.lower():
            score += 10
    return min(score, 30)


def resolution_score(text: str) -> int:
    score = 0
    for w in resolution_words:
        if w in text.lower():
            score += 10
    return min(score, 30)


def sentiment_score(text: str) -> int:
    polarity = TextBlob(text).sentiment.polarity
    return int((polarity + 1) * 20)


def quality_scores(agent_text: str, customer_text: str) -> dict:
    s = sentiment_score(customer_text)
    p = politeness_score(agent_text)
    r = resolution_score(agent_text)
    total = s + p + r
    return {
        "sentiment": s,
        "politeness": p,
        "resolution": r,
        "total": total,
    }


try:
    import ipywidgets as widgets
    from IPython.display import display
    notebook_mode = True
except ImportError:
    notebook_mode = False


def evaluate(btn=None):
    agent = agent_input.value
    customer = customer_input.value
    result = quality_scores(agent, customer)

    output.clear_output()
    with output:
        print("Sentiment Score:", result["sentiment"])
        print("Politeness Score:", result["politeness"])
        print("Resolution Score:", result["resolution"])
        print("Total Quality Score:", result["total"])


if notebook_mode:
    agent_input = widgets.Textarea(description="Agent:", layout=widgets.Layout(width='500px'))
    customer_input = widgets.Textarea(description="Customer:", layout=widgets.Layout(width='500px'))
    button = widgets.Button(description="Audit Quality")
    output = widgets.Output()

    button.on_click(evaluate)
    display(agent_input, customer_input, button, output)
else:
    def run_cli() -> None:
        print("AI-Powered Customer Support Quality Auditor")
        print("Enter the agent transcript and customer transcript below.")
        print()

        agent_text = input("Agent transcript: ")
        customer_text = input("Customer transcript: ")
        result = quality_scores(agent_text, customer_text)

        print("\nSentiment Score:", result["sentiment"])
        print("Politeness Score:", result["politeness"])
        print("Resolution Score:", result["resolution"])
        print("Total Quality Score:", result["total"])

    if __name__ == "__main__":
        run_cli()

