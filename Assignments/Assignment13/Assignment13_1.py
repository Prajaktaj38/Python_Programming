############################################################
#
# Function Name    : RectangleArea
# Description      : Accept length and width of rectangle
#                    and return its area
# Input            : float, float
# Output           : float
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(1)
# Space Complexity : O(1)
#
############################################################

def RectangleArea(Length, Width):
    fArea = 0.0

    fArea = Length * Width

    return fArea


def main():
    fLength = float(input("Enter Length : "))
    fWidth = float(input("Enter Width : "))

    if(fLength <= 0 or fWidth <= 0):
        print("Enter valid length and width")
        return

    fRet = RectangleArea(fLength, fWidth)

    print(f"Area of Rectangle : {fRet}")


if __name__ == "__main__":
    main()