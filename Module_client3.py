from Arihmatic import Addition, Substarction
def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter Second number : "))

    Ans = Addition(value1, value2)    
    print("Addition is : ", Ans)

    Result = Substarction(value1, value2)    
    print("Substraction is : ", Result)

if __name__ == "__main__" :
    main()