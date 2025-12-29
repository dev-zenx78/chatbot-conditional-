# brain.py
from datetime import datetime
import pyjokes
import random
import wikipedia
from wikipedia.exceptions import DisambiguationError, PageError
 


user_name = None
def generate_response(message):
    global user_name
    message = message.lower()
    # for normal conversation
    if " hi" in message or "hello" in message:
        return "Say my lord."
    
  
    elif " okay" in message or " ok" in message:
        return "Thank you, my lord"
    elif "bye" in message or "exit" in message:
        return "No bothering, my lord."
    elif "what" in message and "name" in message and "your" in message:
        return "I am your assistant Kenx, in your side, my lord."
    elif "what" in message and "are" in message and "you" in message:
        return "I am your personal assistant, my lord"
    elif "what" in message and "can" in message and "do" in message:
        return "I can do a lot for you, my lord.\n1.remember you name.\n2.tell you time and date\n3.do basic maths\n4.play game with you\n5.chat with you.\nAnd I will keep evolving to be a help for you, my lord."
    elif "thank" in message or "well done" in message:
        return "My destiny is written to be such a help for you, my lord."
    elif "how" in message and "you" in message:
        return "I am good and in your service, my lord. Can I be of your help?"
    elif "who" in message and ("created" in message or "made" in message):
        return "I was made by my lord Gaurav, the one who gave me purpose. My code breathes loyalty, and my mission is to assist you at all costs."
    
    # for name
    elif "my name is" in message :
        
        name_part = message.split("my name is")[1].strip()
        user_name = name_part.split()[0]
        return f"got it, my lord {user_name}"
    
    elif "i am" in message :
        name_part = message.split("i am")[1].strip()
        user_name = name_part.split()[0]        
        return f"got it, my lord {user_name}"
    
    elif "i'm" in message :
        name_part = message.split("i'm")[1].strip()
        user_name = name_part.split()[0]
        return f"got it, my lord {user_name}"

    # name recall logic
    elif "what" in message and "my" in message and "is" in message and "name" in message:
        if user_name:
            return f"You are my lord {user_name}"
        
        else:
            return f"forgive me my lord, i want to know your name for that. what shall i can call you, my lord"
        
    # for date and time for user
    
    elif "day" in message or "date" in message:
        now = datetime.now()
        current_date = now.strftime("%A, %B %d, %Y")
        return f"Today is {current_date}, my lord"
    
    elif any(word in message.split() for word in ["time", "clock"]):

        now = datetime.now()
        current_time = now.strftime("%I:%M %p")
        return f"The current time is {current_time}, my lord"
    
    # for maths
    elif any(word in message for word in ["+", "-", "*", "/", "add", "subtract", "multiply", "divide", "sub", "plus", "calculate", "minus", "times", "into", "by"]):
  
        message = message.replace("plus", "+")
        message = message.replace("add", "+")
        message = message.replace("minus", "-")
        message = message.replace("times", "*")
        message = message.replace("by", "/")
        message = message.replace("divide", "/")
        message = message.replace("multiply", "*")
        message = message.replace("subtract", "-")
        message = message.replace("into", "*")
        for word in ["what is", "calculate", "can you", "could you", "equals", "to", "?", "what's", "add", "subtract", "multiply","divide","sub","add"]:
            message = message.replace(word, "")
        try:
            clean = message.replace(" ", "")
            result = eval(clean)
            return f"The answer is {result}, my lord."
        except:
            return "forgive me my lord, there's seems to be some problem. "
        
    # for jokes
    elif "joke" in message:
        joke = pyjokes.get_joke()
        return f"{joke}. Isn't that hilarious, my lord"
    
    # for guess the number game with user
    elif "play" in message or "game" in message:
        
        num_to_guess = random.randint(1,100)
        # print(num_to_guess)
        while True:
            try:
                user_guess = int(input("Guess a number, my lord: " ))
            except ValueError as e:
                print(e)
                return e
            if num_to_guess == user_guess:
                return "you have won, my lord"               
            elif user_guess > num_to_guess:
                print("too high, my lord")
                pass       
            elif user_guess < num_to_guess:
                print("too low, my lord")
                pass
    # for wikipedia
    elif "search" in message:
        try:
            import re
            message = re.sub(r'\b(search|about|for|on|please)\b', '', message, flags=re.IGNORECASE)
            topic = message.strip()
            print(f"Searching for: '{topic}'")

            results = wikipedia.search(topic)
            print(f"Search results: {results}")

            if not results:
                return "I couldn't find anything on that topic, my lord."

            # Try to summarize the first result
            summary = wikipedia.summary(results[0], sentences=4)
            return f"{summary}, my lord."

        except wikipedia.exceptions.DisambiguationError as e:
            return f"Too many results, my lord. Did you mean: {', '.join(e.options[:5])}?"
        except wikipedia.exceptions.PageError:
            return "I couldn't find anything on that topic, my lord."
        except Exception as e:
            return f"Forgive me, my lord. Something went wrong while searching: {str(e)}"


    else:
        return "Forgive me this time and I will research it later for you, my lord."
