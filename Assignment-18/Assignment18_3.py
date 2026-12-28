"""
Accept n number from user and store it into list.
Return minimum element in that list
"""

def max(list):
    min = list[0]
    for i in list:
        if(min > i):
            min = i
    return min

def main():
    size = int(input("Enter the size of list : "))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Addition of numbers in list : ",max(list))


if __name__ == "__main__":
    main()

