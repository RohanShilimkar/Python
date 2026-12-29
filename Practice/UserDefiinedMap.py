
def CheckEven(No):
    return No % 2 == 0

def Increment(No):
    return No + 1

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
        # Result.append = Task(no)

    return Result


def main():
    Data = [1,2,3,4,5,6]

    print("Inpuut Data : ",Data)

    fData = list(filterX(CheckEven,Data))
    print("Data After Filter: ",fData)

    mData = list(mapX(Increment,fData))
    print("Data After Map: ",mData)


if __name__ =="__main__":
    main()