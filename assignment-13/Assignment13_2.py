#problem: Accept radius and calculate area

def Algebra(radius,PI=3.14):
    Area = PI*radius*radius
    return Area

def main():
    iRet = 0

    iRadius = int(input("Enter Radius Of Circle:"))

    iRet = Algebra(iRadius)

    print("Area Of circle is : ",iRet)

if __name__ =="__main__" :
    main()