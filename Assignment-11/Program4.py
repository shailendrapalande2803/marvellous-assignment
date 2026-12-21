
def reverseNumber(list):
    reverseList=[]
    for i in range(len(list)-1,-1,-1):
        reverseList.append(list[i])
    return reverseList

def main():
    list = [int(i) for i in input("Enter the number : ")]
    print("Reverse of number : ",reverseNumber(list))


if __name__ == "__main__":
    main()