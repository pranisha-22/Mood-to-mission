import random


# Display a motivational message based on mood
def get_message(mood):

    messages = {
        "happy": ["Keep sharing your positive energy!"],
        "sad": ["Small steps can make a difference."],
        "stressed": ["Take a breath. One thing at a time."],
        "angry": ["Pause and give yourself some space."],
        "tired": ["Rest is productive too."]
    }

    if mood in messages:
        message = random.choice(messages[mood])
        print("\nYour Motivation:")
        print(message)

    else:
        print("You can always try again!")
