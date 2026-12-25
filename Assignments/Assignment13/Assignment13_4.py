############################################################
#
# Function Name    : DecimalToBinary
# Description      : Accept a decimal number and return
#                    its binary equivalent
# Input            : int
# Output           : str
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(log N)
# Space Complexity : O(log N)
#
############################################################

def DecimalToBinary(No):
    iDigit = 0
    Arr = []

    if(No == 0):
        return "0"

    while(No != 0):
        iDigit = No % 2
        Arr.append(str(iDigit))
        No = No // 2

    Arr.reverse()

    return "".join(Arr)


def main():
    iValue = int(input("Enter Number : "))

    if(iValue < 0):
        print("Enter non-negative number")
        return

    sRet = DecimalToBinary(iValue)

    print(f"Binary Equivalent : {sRet}")


if __name__ == "__main__":
    main()