def FactorialX(No):

    Fact=1
    for i in range(1,No+1):
        Fact = Fact * i         # math.factorial()
    return Fact
    

def main():

    Value = int(input("Enter a Number :"))
    Ans = FactorialX(Value)

    print("Factorial of ",Value ,"is",Ans)
  
if __name__=="__main__":
    main()