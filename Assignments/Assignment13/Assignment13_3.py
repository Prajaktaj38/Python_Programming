############################################################
#
# Function Name    : ChkPerfect
# Description      : Accept a number and check whether
#                    it is a perfect number or not
# Input            : int
# Output           : bool
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(N)
# Space Complexity : O(1)
#
############################################################

def ChkPerfect(No):
    iSum = 0

    if(No <= 1):
        return False

    for i in range(1, (No // 2) + 1):
        if(No % i == 0):
            iSum = iSum + i

    if(iSum == No):
        return True
    else:
        return False


def main():
    iValue = int(input("Enter Number : "))

    bRet = ChkPerfect(iValue)

    if(bRet == True):
        print(f"{iValue} is Perfect Number")
    else:
        print(f"{iValue} is not Perfect Number")


if __name__ == "__main__":
    main()