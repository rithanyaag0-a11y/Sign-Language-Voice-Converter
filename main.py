# Sign Language to Voice Converter (Basic Demo)

def convert_sign_to_text(sign):
    signs = {
        "A": "Hello",
        "B": "Thank you",
        "C": "Good Morning"
    }
    return signs.get(sign, "Unknown Sign")

def text_to_voice(text):
    print("Voice Output:", text)  # simple output

# Example
sign_input = input("Enter Sign: ")
text = convert_sign_to_text(sign_input)
text_to_voice(text)
print("Feature added")