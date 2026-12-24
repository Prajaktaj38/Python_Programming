def Summation(values):
    sum = 0

    for x in values:
        sum = sum + x

    return sum

def main():
    data = []
   
    size =  int(input("Enter number of elements : "))
   
    print("Please enter the elements")
   
    for i in range(size):
        No = int(input())
        Data.append(No)
        
    Answer = Summation(Data)
    print("Summation is : ", Answer)   

if __name__ == "__main__":
    main()

