Python 3.11.2 (tags/v3.11.2:878ead1, Feb  7 2023, 16:38:35) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a= input("enter thhe number").split()
enter thhe number23
>>> a= input("enter thhe number").split()
enter thhe number10,20,30,40,50,60
>>> print(a)
['10,20,30,40,50,60']
>>> a=list(map(int,input("enter the number")))
enter the number20,30,40,50,60,70,70,90,100
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a=list(map(int,input("enter the number")))
ValueError: invalid literal for int() with base 10: ','
>>> a=list(map(int,input("enter the number").split()))
enter the number10 20 30
>>> print(a)
[10, 20, 30]
