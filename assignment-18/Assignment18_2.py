# Problem: Write a program that accepts n numbers from user store it into a list 
#          and return Maximum from it 

def Max(data):
    iMax = data[0]

    for i in range(len(data)):
        if(data[i]>iMax):
            iMax = data[i]

    return iMax
    
def main():
    iRet = 0
    data = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(iSize):
        iNo = int(input("Enter the Number : "))
        data.append(iNo)

    iRet = Max(data)

    print("MAximum is : ", iRet)

if __name__ == "__main__":
    main()