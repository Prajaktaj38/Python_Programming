def factorial(No):
    temp = 1
    for i in range(1, No+1):
        temp = temp * i     
        
    return temp


def main():
    iValue1 = int(input("Enter number : "))

    iRet = factorial(iValue1)

    print(iRet)

if __name__ == "__main__":
    main()