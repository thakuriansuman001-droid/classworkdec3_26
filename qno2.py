character = input("Enter a character: ")
if character in 'AEIOUaeiou' and len(character) == 1:
    print("The character is a vowel.")
elif len(character) == 1:
    print("The character is a consonant.")
else: 
    print("Invalid input. Please enter a single character.")