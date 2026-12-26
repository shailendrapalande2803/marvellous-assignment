"""
Print from 10 to 1 on screen
"""

def fun(no):
    for i in range(no,0,-1):
        print(i, end=" ")
    print()
def main():
    fun(10)

if __name__ == "__main__":
    main()