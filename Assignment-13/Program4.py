
def binaryNumber(no):
    list =[]
    while(no>0):
        remainder = no%2
        list.append(remainder)
        no = no //2
    return list

def main():
    print("Binary number is : ",*binaryNumber(int(input("Enter the number : "))))

if __name__ == "__main__":
    main()