import streamlit as st
import nltk
import random
import json
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required nltk data
nltk.download('punkt')
nltk.download('wordnet')

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

# Load intents
with open('intents.json') as file:
    data = json.load(file)

# Preprocess user text
def preprocess(sentence):
    words = word_tokenize(sentence)
    words = [lemmatizer.lemmatize(word.lower()) for word in words]
    return words

# Match intent
def match_intent(user_input):
    user_words = preprocess(user_input)

    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = preprocess(pattern)

            if set(pattern_words).intersection(set(user_words)):
                return random.choice(intent['responses'])

    return "Sorry, I didn't understand that."

# -------------------------------
# Streamlit UI
# -------------------------------

st.title("🤖 Chatbuddy")
st.write("simple chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:

    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Generate response
    response = match_intent(user_input)

    # Add bot response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)