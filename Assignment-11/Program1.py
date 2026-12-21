

def findPrimeNumber(no):
   if (no<=1):
       return False
   i=2
   while(i*i<no):
       if(no%i==0):
           return False
       i = i+1
   else:
       return True
    
def main():
    no = int(input("Enter the number : "))
    if(findPrimeNumber(no)):
        print("Prime number")
    else:
        print("Not a prime number")

if __name__=="__main__":
    main()