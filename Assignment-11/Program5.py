
def checkPalimdrome(list):
    reverseList = []
    for i in range(len(list)-1,-1,-1):
        reverseList.append(list[i])
    return (reverseList==list)

def main():
    list = [int(d) for d in input("Enter the Number")]
    if(checkPalimdrome(list)):    
        print("Number is palimdrome")
    else:
        print("Number is not palimdrome")

if __name__ == "__main__":
    main()