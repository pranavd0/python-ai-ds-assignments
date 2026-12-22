#problem: Accept marks and display grade
#
#   Marks           Grade
#   --------------------------------
#   >= 75           Distinction
#   >= 60           First Class
#   >= 50           Second Class
#   <  50           Fail
#   --------------------------------

def chckGrade(A):
    if(A >= 75):
        return "Distinction"
    elif(A >= 60):
        return "First Class"
    elif(A >= 50):
        return "Second Class"
    else:
        return "Fail"

def main():
    sRet = ''

    iMarks = int(input("Enter The Marks: "))

    sRet = chckGrade(iMarks)

    print("Grade is :",sRet)

if __name__ =="__main__" :
    main()