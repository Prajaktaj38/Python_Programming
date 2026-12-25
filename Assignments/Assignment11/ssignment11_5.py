############################################################
#
# Function Name    : ChkPalindrome
# Description      : Accept a number and check whether
#                    it is a palindrome or not
# Input            : int
# Output           : bool
# Author           : Prajakta Jadhav
# Date             : 24/12/2026
# Time Complexity  : O(log N)
# Space Complexity : O(1)
#
############################################################

def ChkPalindrome(No):
    if(No < 0):
        return False

    iOriginal = No
    iDigit = 0
    iRev = 0

    while(No != 0):
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    if(iOriginal == iRev):
        return True
    else:
        return False


def main():
    iValue = int(input("Enter Number : "))

    bRet = ChkPalindrome(iValue)

    if(bRet == True):
        print(f"{iValue} is palindrome")
    else:
        print(f"{iValue} is not palindrome")


if __name__ == "__main__":
    main()