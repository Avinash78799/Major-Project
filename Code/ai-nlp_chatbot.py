import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

class MentalHealthChatbot:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained("gpt2")
        self.model = AutoModelForCausalLM.from_pretrained("gpt2")

    def generate_response(self, user_input, max_length=50):
        input_ids = self.tokenizer.encode(user_input, return_tensors="pt")
        response_ids = self.model.generate(input_ids, max_length=max_length, num_return_sequences=1)

        response = self.tokenizer.decode(response_ids[0], skip_special_tokens=True)
        return response

# Initialize the chatbot
chatbot = MentalHealthChatbot()

# Conversation loop
print("Mental Health Chatbot: Hello! How can I help you today?")
while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Mental Health Chatbot: Goodbye! Take care.")
        break
    
    response = chatbot.generate_response(user_input)
    print("Mental Health Chatbot:", response)
