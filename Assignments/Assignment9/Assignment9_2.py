def chkGreater(No1, No2):
    if(No1 > No2):
        return No1
    else:
        return No2

def main():
    iValue1 = int(input("Enter First number : "))
    iValue2 = int(input("Enter Second number : "))

    if(iValue1 == iValue2):
        print("Both numbers are equal")

    else:
        iRet = chkGreater(iValue1, iValue2)
        print(f"{iRet} is greater")

if __name__ == "__main__":
    main()