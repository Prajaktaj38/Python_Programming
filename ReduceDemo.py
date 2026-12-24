from functools import reduce

def Addition(A, B):
    return A+B

def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ", Data)
    
    fData = list(filter(CheckEven , Data))
    print("Data after filter : ", fData)

    Mdata = list(filter(Increment, fData))
    print("Data after map : ", Mdata)

    Mdata = reduce(Addition, Mdata)
    print("Data after reduce", Mdata)

if __name__ == "__main__" :
    main()