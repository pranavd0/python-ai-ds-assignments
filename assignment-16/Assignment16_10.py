# problem : define function which takes name as input and prints its length

def length(name):
    print("Length of Your Name is : ", len(name))
    
def main():
    name = input("Enter Your Name : ")

    length(name)

if __name__ == "__main__":
    main()