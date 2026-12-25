############################################################
#
# Function Name    : DisplayForward
# Description      : Accept a number and return numbers
#                    from 1 to N in forward order
# Input            : int
# Output           : list
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(N)
# Space Complexity : O(N)
#
############################################################

def DisplayForward(No):
    Arr = []

    for i in range(1, No + 1):
        Arr.append(i)

    return Arr


def main():
    iValue = int(input("Enter Number : "))

    Ret = DisplayForward(iValue)

    print(*Ret)


if __name__ == "__main__":
    main()