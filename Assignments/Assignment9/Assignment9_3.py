def DisplaySquare(No1):
    Ans = No1 * No1
    return Ans

def main():
    ival1 = int(input("Enter number : "))

    iRet = DisplaySquare(ival1)

    print(f"Square of {ival1} is : {iRet} ")

if __name__ == "__main__":
    main()    
