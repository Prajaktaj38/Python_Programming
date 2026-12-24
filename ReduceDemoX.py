from functools import reduce

CheckEven = lambda No : No % 2 == 0

Addition = lambda A, B: A+B


def Increment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ", Data)
    
    fData = list(filter(CheckEven , Data))
    print("Data after filter : ", fData)

    Mdata = list(filter(Increment, fData))
    print("Data after map : ", Mdata)

    Rdata = reduce(Addition, Mdata)
    print("Data after reduce", Rdata)

if __name__ == "__main__" :
    main()