############################################################
#
# Function Name    : DisplayReverse
# Description      : Accept a number and return numbers
#                    from N to 1 in reverse order
# Input            : int
# Output           : list
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(N)
# Space Complexity : O(N)
#
############################################################

def DisplayReverse(No):
    Arr = []

    for i in range(No, 0, -1):
        Arr.append(i)

    return Arr


def main():
    iValue = int(input("Enter Number : "))

    Ret = DisplayReverse(iValue)

    print(*Ret)


if __name__ == "__main__":
    main()