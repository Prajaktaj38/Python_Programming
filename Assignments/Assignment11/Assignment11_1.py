############################################################
#
# Function Name    : ChkPrime
# Description      : Accept a number and check whether
#                    it is prime or not
# Input            : int
# Output           : bool
# Author           : Prajakta Jadhav
# Date             : 24/12/2026
# Time Complexity  : O(N)
# Space Complexity : O(1)
#
############################################################

def ChkPrime(No):
    if(No <= 1):
        return False

    for i in range(2, No):
        if(No % i == 0):
            return False

    return True


def main():
    iValue = int(input("Enter Number : "))

    bRet = ChkPrime(iValue)

    if(bRet == True):
        print(f"{iValue} is prime")
    else:
        print(f"{iValue} is not prime")


if __name__ == "__main__":
    main()