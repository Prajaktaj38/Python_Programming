import Arihmatic
def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter Second number : "))

    Ans = Arihmatic.Addition(value1, value2)    
    print("Addition is : ", Ans)

    Result = Arihmatic.Substarction(value1, value2)    
    print("Substraction is : ", Result)

if __name__ == "__main__" :
    main()