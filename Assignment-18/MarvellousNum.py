#Using while loop
def chkPrime(no):
    if no <= 1 :
        False
    if no == 2 :
        return True
    i = 2
    while(i*i<=no):
        if no % i == 0:
            return False
        i = i + 1
    return True

#Using Exponetional operator
def checkPrime(no):
    if no <= 1:
        return False
    for i in range(2,int(no**0.5)+1):
        if no % i == 0:
            return False
    return True


def addition(list):
    sum = 0
    for i in list:
        sum = sum + i
    return sum