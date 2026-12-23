def Display(a):
    
    print(" Value : ", a)
    print(" variable type : ", type(a))
    print("Memeory Address : ",id(a) )

def main():
    iValue = int(input("Enter number : "))
    Display(iValue)

if __name__ == "__main__":
    main()