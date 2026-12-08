text = input("Metin girin: ")

text = text.replace(' ', '')

if len(text) > 0 and text.upper() == text[::-1].upper():
    print("It's a palindrome")
else:
    print("It's not a palindrome")
