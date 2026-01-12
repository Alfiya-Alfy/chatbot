import nltk
import random
import string

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize, sent_tokenize

nltk.download('punkt')
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

with open("chatbot_data.txt", "r", encoding="utf-8") as f:
    corpus = f.read().lower()

sent_tokens = sent_tokenize(corpus)

def LemNormalize(text):
    return [lemmatizer.lemmatize(word) for word in word_tokenize(
        text.lower().translate(str.maketrans('', '', string.punctuation))
    )]

greeting_inputs = ("hi", "hello", "hey")
greeting_responses = ["Hello!", "Hi!", "Hey there!"]

def greeting(sentence):
    for word in sentence.split():
        if word.lower() in greeting_inputs:
            return random.choice(greeting_responses)

def chatbot_response(user_input):
    sent_tokens.append(user_input)

    vectorizer = TfidfVectorizer(tokenizer=LemNormalize, stop_words='english')
    tfidf = vectorizer.fit_transform(sent_tokens)

    similarity = cosine_similarity(tfidf[-1], tfidf)
    idx = similarity.argsort()[0][-2]
    score = similarity.flatten()[-2]

    sent_tokens.pop()

    if score == 0:
        return "Sorry, I didn't understand that."
    else:
        return sent_tokens[idx]
