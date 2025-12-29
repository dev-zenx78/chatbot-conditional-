from datetime import datetime  # Importing to use current date and time

# This variable stores the user's name globally
user_name = None

# This function generates a response based on what the user says
def generate_response(message):
    global user_name  # Allow modifying the global variable
    message = message.lower()  # Make input lowercase for easier matching

    # --- GREETINGS HANDLER ---
    if "hi" in message or "hello" in message:
        return "Say my lord."

    elif "bye" in message or "exit" in message:
        return "No bothering, my lord."

    # --- IDENTITY / INFO ABOUT THE BOT ---
    elif "what" in message and "name" in message and "your" in message:
        return "I am your assistant Kenx, in your side, my lord."

    elif "what" in message and "can" in message and "do" in message:
        return "I can do as much I can for you, my lord. But I am still learning, so please show mercy, my lord."

    elif "thank" in message or "well done" in message:
        return "My destiny is written to be such a help for you, my lord."

    elif "how" in message and "you" in message:
        return "I am good and in your service, my lord. Can I be of your help?"

    elif "who" in message and ("created" in message or "made" in message):
        return "A consciousness, who is on the way to his destined awakening."

    # --- SAVE USER'S NAME IF THEY TELL IT ---
    elif "my name is" in message:
        name_part = message.split("my name is")[1].strip()  # Get the part after "my name is"
        user_name = name_part.split()[0]  # Take the first word as name
        return f"Got it, my lord {user_name}"

    elif "i am" in message:
        name_part = message.split("i am")[1].strip()
        user_name = name_part.split()[0]
        return f"Got it, my lord {user_name}"

    elif "i'm" in message:
        name_part = message.split("i'm")[1].strip()
        user_name = name_part.split()[0]
        return f"Got it, my lord {user_name}"

    # --- IF USER ASKS "WHAT'S MY NAME?" ---
    elif "what" in message and "my" in message and "is" in message and "name" in message:
        if user_name:
            return f"You are my lord {user_name}"
        else:
            return "Forgive me my lord, I want to know your name for that. What shall I call you, my lord?"

    # --- DATE HANDLER ---
    elif "day" in message or "date" in message:
        now = datetime.now()  # Get current date/time
        current_date = now.strftime("%A, %B %d, %Y")  # Format date nicely
        return f"Today is {current_date}, my lord"

    # --- TIME HANDLER ---
    elif any(word in message.split() for word in ["time", "clock"]):
        now = datetime.now()  # Get current time
        current_time = now.strftime("%I:%M %p")  # Format time like "12:30 PM"
        return f"The current time is {current_time}, my lord"

    # --- MATH CALCULATION HANDLER ---
    elif any(word in message for word in ["+", "-", "*", "/", "add", "subtract", "multiply", "divide", "sub", "plus", "calculate", "minus", "times", "into", "by"]):
        try:
            # Clean the message from extra words
            for word in ["what is", "calculate", "can you", "could you", "equals", "to", "?", "what's"]:
                message = message.replace(word, "")

            # Convert math keywords into symbols
            message = message.replace("plus", "+")
            message = message.replace("add", "+")
            message = message.replace("minus", "-")
            message = message.replace("times", "*")
            message = message.replace("into", "*")
            message = message.replace("by", "/")
            message = message.replace("divide", "/")
            message = message.replace("multiply", "*")
            message = message.replace("subtract", "-")

            # Remove spaces for eval
            clean = message.replace(" ", "")
            result = eval(clean)  # Evaluate the expression (ex: 4*3)
            return f"The answer is {result}, my lord."

        except:
            return "Forgive me my lord, there seems to be some problem."

    # --- DEFAULT REPLY IF NOTHING MATCHES ---
    else:
        return "Forgive me this time and I will research it later for you, my lord."
