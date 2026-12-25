############################################################
#
# Function Name    : DisplayFactors
# Description      : Accept a number and return all
#                    its positive factors
# Input            : int
# Output           : list
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(N)
# Space Complexity : O(N)
#
############################################################

def DisplayFactors(No):
    Arr = []

    No = abs(No)

    for i in range(1, No + 1):
        if(No % i == 0):
            Arr.append(i)

    return Arr


def main():
    iValue = int(input("Enter Number : "))

    if(iValue == 0):
        print("Zero has infinitely many positive factors")
        return

    Ret = DisplayFactors(iValue)

    print("Factors are :", *Ret)


if __name__ == "__main__":
    main()