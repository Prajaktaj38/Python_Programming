############################################################
#
# Function Name    : DisplayGrade
# Description      : Accept marks and return grade
#                    according to obtained marks
# Input            : float
# Output           : str
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(1)
# Space Complexity : O(1)
#
############################################################

def DisplayGrade(Marks):
    if(Marks >= 75):
        return "Distinction"

    elif(Marks >= 60):
        return "First Class"

    elif(Marks >= 50):
        return "Second Class"

    else:
        return "Fail"


def main():
    fMarks = float(input("Enter Marks : "))

    if(fMarks < 0 or fMarks > 100):
        print("Enter valid marks")
        return

    sRet = DisplayGrade(fMarks)

    print(f"Grade : {sRet}")


if __name__ == "__main__":
    main()