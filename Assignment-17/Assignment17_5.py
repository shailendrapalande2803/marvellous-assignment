"""
Check whether nunber is prime or not
"""

def isPrime(no):
    if(no<=1):
        return False
    i=2
    while(i*i <= no):
        if(no % i == 0):
            return False
        i = i + 1
    return True

def main():
    if(isPrime(int(input("Emter the number")))):
        print("It is prime number")
    else:
        print("It is not prime number")

if __name__ == "__main__":
    main()