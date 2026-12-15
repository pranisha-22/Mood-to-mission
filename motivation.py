
import random

def get_message(mood):
    messages = {
        "happy": ["Keep sharing your positive energy!"],
        "sad": ["Small steps can make a difference."],
        "stressed": ["Take a breath. One thing at a time."],
        "angry": ["Pause and give yourself some space."],
        "tired": ["Rest is productive too."]
    }

    if mood in messages:
        print(random.choice(messages[mood]))
    else:
        print("You can always try again!")

get_message("happy")