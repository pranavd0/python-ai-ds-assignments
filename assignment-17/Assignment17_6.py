# Problem: Write a program which accepts one number and displays below pattern.
# Input:  5
# Output:
#         *    *    *    *    *
#         *    *    *    *
#         *    *    *
#         *    *
#         *

def pattern(iNo):

    for i in range(iNo):
        for j in range(1, iNo-i+1):
            print("*   ",end='')
        print()
    
def main():

    iNo = int(input("Enter the Number : "))

    pattern(iNo)
    
if __name__ == "__main__":
    main()