############################################################
#
# Function Name    : Reverse
# Description      : Accept a number and return its
#                    reversed number
# Input            : int
# Output           : int
# Author           : Prajakta Jadhav
# Date             : 24/12/2026
# Time Complexity  : O(log N)
# Space Complexity : O(1)
#
############################################################

def Reverse(No):
    iDigit = 0
    iRev = 0
    iSign = 1

    if(No < 0):
        iSign = -1

    No = abs(No)

    while(No != 0):
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    return iRev * iSign


def main():
    iValue = int(input("Enter Number : "))

    iRet = Reverse(iValue)

    print(f"Reverse number : {iRet}")


if __name__ == "__main__":
    main()