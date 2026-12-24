def Sum(No):
    sum = 0
    for i in range(1, No+1):
        sum = sum + i      
        
    return sum


def main():
    iValue1 = int(input("Enter number : "))

    iRet = Sum(iValue1)

    print(iRet)

if __name__ == "__main__":
    main()