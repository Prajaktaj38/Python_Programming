############################################################
#
# Function Name    : ChkVowel
# Description      : Accept a character and check whether
#                    it is a vowel or consonant
# Input            : str
# Output           : bool
# Author           : Prajakta Jadhav
# Date             : 25/12/2026
# Time Complexity  : O(1)
# Space Complexity : O(1)
#
############################################################

def ChkVowel(Ch):
    if(Ch.lower() in "aeiou"):
        return True
    else:
        return False


def main():
    cValue = input("Enter Character : ")

    if(len(cValue) != 1 or cValue.lower() not in "abcdefghijklmnopqrstuvwxyz"):
        print("Enter valid alphabet")
        return

    bRet = ChkVowel(cValue)

    if(bRet == True):
        print(f"{cValue} is Vowel")
    else:
        print(f"{cValue} is Consonant")


if __name__ == "__main__":
    main()