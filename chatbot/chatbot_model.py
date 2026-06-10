import nltk
import os
import json
import pickle
import random
import numpy as np
from nltk.stem.lancaster import LancasterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# NLP library 
nltk.download('punkt')
stemmer = LancasterStemmer()

print("📁 Current working directory:", os.getcwd())  


with open("intents.json", "r") as file:
    intents = json.load(file)  
     
   


def preprocess_input(user_input):
    tokens = nltk.word_tokenize(user_input)  
    stemmed = [stemmer.stem(word.lower()) for word in tokens]  
    return " ".join(stemmed)  


try:
    with open("data.pickle", "rb") as f:
        vectorizer, model, labels, responses, corpus, tags = pickle.load(f)
    print("✅ Loaded saved model from data.pickle.")


except FileNotFoundError:
    print("📁 data.pickle not found. Training new model...")

    corpus = []  
    tags = []    
    all_responses = {}  

    # intents.json 
    for intent in intents["intents"]:
        tag = intent["tag"]
        all_responses[tag] = intent["responses"]
        for pattern in intent["patterns"]:
            tokens = nltk.word_tokenize(pattern)
            stemmed = [stemmer.stem(word.lower()) for word in tokens]
            processed_text = " ".join(stemmed)
            corpus.append(processed_text)  # pattern add 
            tags.append(tag)               

    # text data  (bag of words)
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(corpus)
    y = tags

    print("🔧 Training model...")
    model = MultinomialNB()  # Naive Bayes Classifier 
    model.fit(X, y)           # training 

    



    
    
    with open("data.pickle", "wb") as f:
        pickle.dump((vectorizer, model, model.classes_, all_responses, corpus, tags), f)

    print("✅ Training complete and model saved!")
    responses = all_responses


print("🤖 Chatbot is ready! Type 'quit' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Bot: Goodbye! 👋")
        break

    
    processed = preprocess_input(user_input)
    X_test = vectorizer.transform([processed])  

    
    probs = model.predict_proba(X_test)[0]
    max_prob_index = np.argmax(probs)
    confidence = probs[max_prob_index]
    predicted_tag = model.classes_[max_prob_index]

    if confidence > 0.5:
        
        response = random.choice(responses[predicted_tag])
    else:
        
        sims = (X_test @ vectorizer.transform(corpus).T).toarray()[0]
        best_match_index = np.argmax(sims)
        fallback_tag = tags[best_match_index]
        response = random.choice(responses[fallback_tag])
        print(f"🤔 Using fallback match with tag: {fallback_tag}")

    print("Bot:", response)
