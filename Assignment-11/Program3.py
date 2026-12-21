def sum(list):
    sum = 0
    for i in range(len(list)):
        sum = sum + list[i]
    return sum


def main():
    list = [int(d) for d in input("Enter the number : ")]
    print("Sum of digits in number : ",sum(list))


if __name__ == "__main__":
    main()