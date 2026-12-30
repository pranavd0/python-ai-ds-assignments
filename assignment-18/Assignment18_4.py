

# Problem: Write a program that accepts n numbers from user store it into a list 
#          and accept one more number calculate its freq

def countFreq(data, iNo):
    iFreq = 0

    for i in range(len(data)):
        if(data[i]==iNo):
            iFreq += 1

    return iFreq
    
def main():
    iRet = 0
    data = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(iSize):
        iNo = int(input("Enter the Number : "))
        data.append(iNo)

    iNo = int(input("Enter the Number whose frequency needs to be calculated : "))

    iRet = countFreq(data, iNo)

    print("Frequency is : ", iRet)

if __name__ == "__main__":
    main()
