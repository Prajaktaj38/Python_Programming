############################################################
#
# Function Name    : SumDigits
# Description      : Accept a number and return the
#                    summation of its digits
# Input            : int
# Output           : int
# Author           : Prajakta Jadhav
# Date             : 24/12/2026
# Time Complexity  : O(log N)
# Space Complexity : O(1)
#
############################################################

def SumDigits(No):
    iDigit = 0
    iSum = 0

    No = abs(No)

    while(No != 0):
        iDigit = No % 10
        iSum = iSum + iDigit
        No = No // 10

    return iSum


def main():
    iValue = int(input("Enter Number : "))

    iRet = SumDigits(iValue)

    print(f"Summation of digits : {iRet}")


if __name__ == "__main__":
    main()