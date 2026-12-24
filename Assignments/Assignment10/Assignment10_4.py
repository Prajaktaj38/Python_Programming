def PrintEven(No):
    Arr = []
    for i in range(1, No+1):
        if(i % 2 == 0):
            Arr.append(i)        
    return Arr


def main():
    iValue1 = int(input("Enter number : "))

    iRet = PrintEven(iValue1)

    print(iRet)

if __name__ == "__main__":
    main()