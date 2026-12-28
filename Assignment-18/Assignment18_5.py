"""
Accept n number from user and store it into list.
Return addition of all prime number in list.
create a module MarvellousNum with chkPrime()
Main file function name listPrime()
"""

from MarvellousNum import checkPrime,addition

def listPrime(list):
    primeList = []
    for i in list:
        if(checkPrime(i)):
            primeList.append(i)
    return primeList


def main():
    size = int(input("Enter the size of list : "))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original List : ",list)
    primeList = listPrime(list)
    print("Prime number list ",primeList)
    print("Addition of prime numner in list : ",addition(primeList))


if __name__ == "__main__":
    main()