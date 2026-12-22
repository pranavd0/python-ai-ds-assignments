#problem: Accept length and width calculate area

def Algebra(width,length):
    Area = width * length
    return Area

def main():
    iRet = 0

    iWidth = int(input("Enter Width of Rectangle :"))
    iLength = int(input("Enter Length of Rectangle : "))

    iRet = Algebra(iWidth, iLength)

    print("Area Of Raectangle is : ",iRet)

if __name__ =="__main__" :
    main()