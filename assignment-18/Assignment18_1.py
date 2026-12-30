# Problem: Write a program that accepts n numbers from user store it into a list 
#          and return there addition

def Sum(data):
    iSum = 0

    for no in data:
        iSum += no

    return iSum
    
def main():
    iRet = 0
    data = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(iSize):
        iNo = int(input("Enter the Number : "))
        data.append(iNo)

    iRet = Sum(data)

    print("Summation is : ", iRet)

if __name__ == "__main__":
    main()