# Problem: Write a Python program that accepts one number from the user and displays:.
#          Input: 5
#          Output:
#          1   2   3   4   5
#          1   2   3   4   5
#          1   2   3   4   5
#          1   2   3   4   5
#          1   2   3   4   5

def pattern(iNo):

    for i in range(iNo):
        for j in range(1, iNo+1):
            print(j,"  ",end='')
        print()
    
def main():

    iNo = int(input("Enter the Number : "))

    pattern(iNo)
    
if __name__ == "__main__":
    main()