


def multiplicationTable(no):
    list=[]
    for i in range(1,11):
        list.append(no*i)
    return list

def main():
    no=int(input("Enter the number : "))
    print(multiplicationTable(no))

if __name__ == "__main__":
    main()