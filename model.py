pip install textblob ipywidgets
from textblob import TextBlob
import ipywidgets as widgets
from IPython.display import display

polite_words = ["sorry", "please", "thank you", "thanks", "assist", "help"]
resolution_words = ["resolved", "fixed", "done", "completed", "working"]

def politeness_score(text):
    score = 0
    for w in polite_words:
        if w in text.lower():
            score += 10
    return min(score, 30)

def resolution_score(text):
    score = 0
    for w in resolution_words:
        if w in text.lower():
            score += 10
    return min(score, 30)

def sentiment_score(text):
    polarity = TextBlob(text).sentiment.polarity
    return int((polarity + 1) * 20)

def evaluate(btn):
    agent = agent_input.value
    customer = customer_input.values = sentiment_score(customer)
    p = politeness_score(agent)
    r = resolution_score(agent)
    total = s + p + r
    
    output.clear_output()
    with output:
        print("Sentiment Score:", s)
        print("Politeness Score:", p)
        print("Resolution Score:", r)
        print("Total Quality Score:", total)

agent_input = widgets.Textarea(description="Agent:", layout=widgets.Layout(width='500px'))
customer_input = widgets.Textarea(description="Customer:", layout=widgets.Layout(width='500px'))
button = widgets.Button(description="Audit Quality")
output = widgets.Output()

button.on_click(evaluate)

display(agent_input, customer_input, button, output)   give me title for this code to post in github
