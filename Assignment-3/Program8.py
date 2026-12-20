"""
Explain why following code works without declaration
x=100
Compare this with C and Java


Python is dynamically typed and loosely coupled langauge
above code works because PVM manages the type of varibale as int.

In C and Java - we need to declare the type of variable as both langauge are statically typed. 
Declaration is mandatory in C and Java for what is the type of varibale.


C Program 
int x = 100;
printf("%d\n",x);


Java Program
int x=100;
System.out.println(x);

"""

x=100
print(x)