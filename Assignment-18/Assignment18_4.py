"""
Accept n number from user and store it into list.
accept another number from user and return frequency of that number in list
"""

def frequency(list,no):
    count = 0
    for i in list:
        if(no == i):
            count = count + 1
    return count

def main():
    size = int(input("Enter the size of list : "))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    no = int(input("Enter no to search occurence in list : "))
    print("Frequency of number in list : ",frequency(list,no))


if __name__ == "__main__":
    main()