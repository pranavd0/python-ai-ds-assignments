# Problem: Write a program that accepts n numbers from user store it into a list 
#          and return Minimum from it 

def Min(data):
    iMin = data[0]

    for i in range(len(data)):
        if(data[i]<iMin):
            iMin = data[i]

    return iMin
    
def main():
    iRet = 0
    data = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(iSize):
        iNo = int(input("Enter the Number : "))
        data.append(iNo)

    iRet = Min(data)

    print("Minimum is : ", iRet)

if __name__ == "__main__":
    main()