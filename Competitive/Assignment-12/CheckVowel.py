def CheckVowel(Vowel):
    if Vowel == 'a' or Vowel == 'e' or Vowel == 'i' or Vowel == 'o' or Vowel == 'u':
        print("It is Vowel")
    else:
        print("Its is not a Vowel")

def main():
    Value = input("Enter a Vowel: ")

    CheckVowel(Value)

if __name__ == "__main__":
    main()