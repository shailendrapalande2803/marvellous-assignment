

def reverseNumber(list):
    reverseList=[]
    for i in range(len(list)-1,-1,-1):
        reverseList.append(list[i])
    return reverseList


def main():
    no = int(input("Enter the number : "))
    list =[]
    for i in range(1,no+1):
        list.append(i)
    print(*reverseNumber(list))

if __name__ == "__main__":
    main()