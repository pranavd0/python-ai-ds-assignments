# problem : define function which prints first 10 even numbers

def display():
    iNo = 1
    iCnt = 1

    while(iNo <= 10):
        if(iCnt % 2 == 0):
            print(iCnt)
            iNo=iNo+1

        iCnt = iCnt + 1
    
def main():
    display()

if __name__ == "__main__":
    main()