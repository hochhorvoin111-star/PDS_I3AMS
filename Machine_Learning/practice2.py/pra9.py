"""Naive Bayes spam filter"""

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

spam = [
    "Win a free phone now", "Claim your cash prize today",
    "Free entry to win money", "Urgent! Your account won a reward",
    "Get cheap loans now", "Click here for a free gift",
    "You are selected for a cash bonus", "Limited offer, buy now and save",
    "Congratulations, you won the lottery", "Earn money fast from home",
]
ham = [
    "Are we meeting for lunch today", "Please send me the homework",
    "I will call you tonight", "Can you help me with my Python code",
    "The class starts at nine", "Happy birthday, see you soon",
    "Did you finish the report", "Mom wants you to buy rice",
    "Let's study together tomorrow", "Thanks for your help yesterday",
]
messages = spam + ham
labels = ["spam"] * len(spam) + ["not spam"] * len(ham)

model = make_pipeline(CountVectorizer(), MultinomialNB())
model.fit(messages, labels)

new = ["Win free cash now", "Can we study Python tonight",
       "Claim your free prize", "Send me the report please",
       "You won a free gift"]
for text, result in zip(new, model.predict(new)):
    print(f"{result:8} <- {text}")