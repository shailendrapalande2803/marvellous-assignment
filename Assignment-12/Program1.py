

def chkVowelorConsonant(value):
    vowelList = ['a','i','o','u','e']
    for i in vowelList:
        if (i == value):
            return True

def main():
    char = input("Enter the charcter")
    if(chkVowelorConsonant(char)):
        print("It is vowel")
    else:
        print("It is consonant")

if __name__ == "__main__":
    main()