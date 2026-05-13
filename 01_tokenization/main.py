import tiktoken

enc=tiktoken.encoding_for_model("gpt-4o")
text = "Hey there I am Martha"

tokens=enc.encode(text)

print("Tokens", tokens)

decoded = enc.decode([25216, 1354, 357, 939, 75718])

print ("Decoded:",decoded)