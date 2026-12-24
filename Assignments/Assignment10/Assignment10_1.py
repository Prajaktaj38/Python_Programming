def DisplayTbl(No):
    Arr = []

    for i in range(1, 11):
        Arr.append(No*i)
        
    return Arr


def main():
    iValue1 = int(input("Enter number : "))

    iRet = DisplayTbl(iValue1)

    print(iRet)

if __name__ == "__main__":
    main()