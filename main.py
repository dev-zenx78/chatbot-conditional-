# main.py

# chat GTP said something about this code below:
# def get_user_input():
#     user_input = input("User: ")
#     return user_input

# def respond_to_use(message):
#     if message in ["hi", "hello"]:
#         print("Below the under your mighty power, my lord. In which sense could I be of your help?")
#         return True
#     elif message in ["bye", "exit"]:
#         print("It has been my pleasure, my lord, to talk to you.")
            
#         return False
#     else:
#         print("Please, my lord, forgive me. I do not contain the mere thing you asked of me to be of your use.")
#         return True
  
# while True:
#     user_message = get_user_input()
#     if not respond_to_use(user_message):
#         break
# from datetime import datetime
from brain import generate_response
import pyttsx3
engine = pyttsx3.init()
engine.say("I am your assistant. how can i be a help to you, my lord")
print("kenx: I am your assistant. how can i be a help to you, my lord")
engine.runAndWait()
# def speak(meassage):
#     engine = pyttsx3.init()
#     engine.say(meassage)
#     engine.runAndWait()
while True:
    user_input = input("me: ")
    response = generate_response(user_input)
    # speak(response)
    
    print(f"Kenx: {response}")

    if user_input.lower() in ["bye", "exit"]:
        break
