def isPerfectNumber(no):
    factList = []
    i=1
    while(i < no):
        if (no % i == 0 ):
            factList.append(i)
        i = i + 1
    return (no == sum(factList))

def sum(list):
    sum =0
    for i in list:
        sum = sum + i
    return sum
def main():
    if(isPerfectNumber(int(input("Enter the number : ")))):
        print("It is perfect number")
    else:
        print("It is not perfect number")

if __name__ == "__main__":
    main()