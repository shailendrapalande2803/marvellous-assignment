"""
using map accept list of numbers and eturns list of sqaure of each number
"""



def main():
    size = int(input("Enter the number of elements"))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original list : ", list)
    print("Sqaure of each number in list : ",*map(lambda no: no*no, list))
    pass

if __name__ == "__main__":
    main()