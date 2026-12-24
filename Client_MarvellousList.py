import MarvellousList

def main():
    data = []

    size =  int(input("Enter number of elements : "))
   
    print("Please enter the elements")
   
    for i in range(size):
        No = int(input())
        data.append(No)

    Answer = MarvellousList.Summation(data)
    print("Summation is : ", Answer)    

if __name__ == "__main__":
    main()