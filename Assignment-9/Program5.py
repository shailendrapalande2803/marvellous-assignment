

def chkDivisibleBy3and5(no):
    return no%3==0 and no%5==0


def main():
    no = int(input("Enter the number : "))
    if(chkDivisibleBy3and5(no)):
        print("Number is divisible by 3 & 5")
    else:
        print("Number is not divisible by 3 & 5")
if __name__ == "__main__":
    main()