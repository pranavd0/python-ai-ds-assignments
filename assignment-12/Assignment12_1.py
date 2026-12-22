#problem: Accept one Character and check whether its vowel or consonent

def chckVowel(A):
    A = A.lower()

    if(A == 'a' or
       A == 'e' or
       A == 'i' or
       A == 'o' or
       A == 'u'):
        return True

    return False

def main():
    c = str(input("Enter The Character: "))
    
    bRet = chckVowel(c)

    if bRet :
        print(c,"is a Vowel")
    else :
        print(c,"is a Consonent")

if __name__ =="__main__" :
    main()