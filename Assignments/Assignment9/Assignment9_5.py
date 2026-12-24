def ChkDivisible(No):
    if (No % 3 == 0) and (No % 5 == 0):
        print("Divisible by both 3 and 5")

    elif No % 3 == 0:
        print("Divisible by only 3")

    elif No % 5 == 0:
        print("Divisible by only 5")

    else:
        print("Not divisible by either 3 or 5")

def main():
    ival1 = int(input("Enter number : "))

    iRet = ChkDivisible(ival1)

if __name__ == "__main__":
    main()