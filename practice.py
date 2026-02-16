import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

# Set voice properties (optional)
engine.setProperty('rate', 200)  # Speed
engine.setProperty('volume', 2.0)  # Volume (0.0 to 1.0)

# Define the poem
poem = """hey muskaan
how are you
i hope you are doing well
i am going to tell you poem
Twinkle, twinkle, little star,
How I wonder what you are!
Up above the world so high,
Like a diamond in the sky.
Twinkle, twinkle, little star,
How I wonder what you are!
"""

# Print the poem
print(poem)

# Speak the poem
engine.say(poem)
engine.runAndWait()
