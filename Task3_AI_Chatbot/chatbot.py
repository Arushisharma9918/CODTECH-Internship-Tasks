import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [r"hi|hello|hey", ["Hello!", "Hi there!", "Hey!"]],
    [r"what is your name?", ["I am a Python chatbot created for CODTECH internship."]],
    [r"how are you?", ["I'm doing great! How can I help you?"]],
    [r"what can you do?", ["I can answer simple questions."]],
    [r"quit", ["Bye! Have a great day."]]
]

chatbot = Chat(pairs, reflections)

print("Chatbot: Hello! Type 'quit' to exit.")
chatbot.converse()