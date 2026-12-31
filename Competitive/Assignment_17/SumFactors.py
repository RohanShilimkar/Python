def FactorialX(No):

    Fact = 1
    Sum = 0
    
    for i in range(1,No+1):
        Fact = Fact * i         # math.factorial()
        Sum = Sum + Fact
    return Sum
    

def main():

    Value = int(input("Enter a Number :"))
    Ans = FactorialX(Value)

    print("Sum of Factorial is",Ans)
  
if __name__=="__main__":
    main()