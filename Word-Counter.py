string = input("Input your text: ").strip()
words_list = string.split()
stringNS = string.replace(" ", "")
print(f"You have {len(words_list)} in your text and {len(string)} ASCII characters but without spaces, you have {len(stringNS)}.")