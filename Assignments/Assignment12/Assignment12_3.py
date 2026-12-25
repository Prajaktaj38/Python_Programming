############################################################
#
# Function Name    : Arithmetic
# Description      : Accept two numbers and return
#                    addition, subtraction, multiplication
#                    and division
# Input            : int, int
# Output           : tuple
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(1)
# Space Complexity : O(1)
#
############################################################

def Arithmetic(No1, No2):
    iAdd = No1 + No2
    iSub = No1 - No2
    iMult = No1 * No2

    if(No2 != 0):
        fDiv = No1 / No2
    else:
        fDiv = None

    return iAdd, iSub, iMult, fDiv


def main():
    iValue1 = int(input("Enter First Number : "))
    iValue2 = int(input("Enter Second Number : "))

    iAdd, iSub, iMult, fDiv = Arithmetic(iValue1, iValue2)

    print(f"Addition : {iAdd}")
    print(f"Subtraction : {iSub}")
    print(f"Multiplication : {iMult}")

    if(fDiv is None):
        print("Division by zero is not possible")
    else:
        print(f"Division : {fDiv}")


if __name__ == "__main__":
    main()