def chkPrime(iNo):
    iSum = 0
    
    for i in range(2, iNo+1//2):
        if(iNo % i == 0):
            iSum = iSum + i
    
    return iSum == 0