def isPalindrome(No):
    
    Digits = 0
    Rev = 0
    Temp = No
    
    while(No!=0):
        Digits = No % 10
        Rev = Rev * 10 + Digits
        No = No // 10

    if Rev == Temp:
        print(Temp,"is Palindrome")
    else:
        print(Temp,"is not Plindrome")

def main():

    Value = int(input("Enter a Number: "))
    
    isPalindrome(Value)

if __name__ == "__main__":
    main()