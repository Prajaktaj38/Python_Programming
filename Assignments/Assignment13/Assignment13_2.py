############################################################
#
# Function Name    : CircleArea
# Description      : Accept radius of circle and
#                    return its area
# Input            : float
# Output           : float
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(1)
# Space Complexity : O(1)
#
############################################################

import math


def CircleArea(Radius):
    fArea = 0.0

    fArea = math.pi * Radius * Radius

    return fArea


def main():
    fRadius = float(input("Enter Radius : "))

    if(fRadius <= 0):
        print("Enter valid radius")
        return

    fRet = CircleArea(fRadius)

    print(f"Area of Circle : {fRet:.2f}")


if __name__ == "__main__":
    main()