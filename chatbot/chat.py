import nltk
from nltk.stem.lancaster import LancasterStemmer
import pickle
import random
import numpy as np

# Initialize stemmer and download tokenizer
stemmer = LancasterStemmer()
nltk.download('punkt')

# Load saved model and data including corpus and tags for fallback similarity
with open("chatbot/data.pickle", "rb") as f:
    vectorizer, model, labels, responses, corpus, tags = pickle.load(f)

# Preprocess user input
def preprocess(text):
    tokens = nltk.word_tokenize(text)
    stemmed = [stemmer.stem(w.lower()) for w in tokens]
    return " ".join(stemmed)

# Chat loop
def chat():
    print("🤖 Hello! I'm your assistant. Type something to begin. (type 'quit' to exit)")

    fallback_responses = [
        "Sorry, I didn't understand that.",
        "Can you rephrase that?",
        "I'm not sure I got that. Try again?"
    ]

    while True:
        inp = input("You: ").strip()

        if inp.lower() == "quit":
            print("👋 Goodbye!")
            break

        if not inp:
            print("Bot: Please say something.")
            continue

        try:
            # Preprocess the input
            processed = preprocess(inp)

            # Convert the input into feature vector
            vec = vectorizer.transform([processed])

            if hasattr(model, "predict_proba"):
                # Get probabilities and predicted label
                pred_probs = model.predict_proba(vec)[0]
                max_prob = np.max(pred_probs)
                pred_index = np.argmax(pred_probs)
                pred_tag = labels[pred_index]

                # If probability is high enough, respond with a valid response
                if max_prob > 0.5:
                    print("Bot:", random.choice(responses[pred_tag]))
                else:
                    # Similarity-based fallback
                    sims = (vec @ vectorizer.transform(corpus).T).toarray()[0]
                    best_match_index = np.argmax(sims)
                    fallback_tag = tags[best_match_index]

                    # If similarity is very low, use canned fallback response
                    if sims[best_match_index] < 0.1:
                        print("Bot:", random.choice(fallback_responses))
                    else:
                        print(f"Bot: {random.choice(responses[fallback_tag])} (fallback match)")
            else:
                # If predict_proba doesn't exist, use simple prediction
                pred_tag = model.predict(vec)[0]

                # Ensure predicted tag exists in responses
                if pred_tag in responses:
                    print("Bot:", random.choice(responses[pred_tag]))
                else:
                    print("Bot:", random.choice(fallback_responses))

        except Exception as e:
            print("Bot: Sorry, something went wrong. 🤖")
            # Uncomment below to debug
            # print("Error:", str(e))

# Start chat
chat()
