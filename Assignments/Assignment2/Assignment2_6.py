def Addition(iNo1, iNo2):
    Ans = iNo1 + iNo2
    return Ans

def Substraction(iNo1, iNo2):
    Ans = iNo1 - iNo2
    return Ans

def Multiplication(iNo1, iNo2):
    Ans = iNo1*iNo2
    return Ans

def Division(iNo1, iNo2):
    if((iNo1 < 1) or (iNo2 < 1)):
        return
    elif(iNo2 > iNo1):
        Ans = iNo2/iNo1
    else:
        Ans = iNo1/iNo2

    return Ans
    

def main():

    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Eneter second number : "))

    iRet = Addition(iValue1, iValue2)
    print("Addition is : ", iRet)

    iRet = Substraction(iValue1, iValue2)
    print("Substarction is : ", iRet)

    iRet = Multiplication(iValue1, iValue2)
    print("Multiplication is : ", iRet)

    iRet = Division(iValue1, iValue2)
    print("Division is : ", iRet)  

if __name__ == "__main__":
    main()