
CheckEven = lambda No: No % 2 == 0

Increment = lambda No: No + 1

Addition = lambda A,B: A + B

def filterX(Task,Elements):
    
    Result = []

    for no in Elements:
        Ret = Task(no)

        if Ret == True:
            Result.append(no)

    return Result

def mapX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
        # Result.append(no)

    return Result

def reduceX(Task,Elements):

    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no)

    return Ret




def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Inpuut Data : ",Data)

    fData = list(filterX(CheckEven,Data))       # 2,4,6,8
    print("Data After Filter: ",fData)

    mData = list(mapX(Increment,fData))         # 3,5,7,9
    print("Data After Map: ",mData)

    rData = reduceX(Addition,mData)
    print("Reduce data :",rData)


if __name__ =="__main__":
    main()