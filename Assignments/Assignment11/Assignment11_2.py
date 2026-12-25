############################################################
#
# Function Name    : CountDigits
# Description      : Accept a number and return the
#                    count of its digits
# Input            : int
# Output           : int
# Author           : Prajakta Jadhav
# Date             : 24/12/2026
# Time Complexity  : O(log N)
# Space Complexity : O(1)
#
############################################################

def CountDigits(No):
    iCount = 0

    No = abs(No)

    if(No == 0):
        return 1

    while(No != 0):
        iCount = iCount + 1
        No = No // 10

    return iCount


def main():
    iValue = int(input("Enter Number : "))

    iRet = CountDigits(iValue)

    print(f"Count of digits : {iRet}")


if __name__ == "__main__":
    main()