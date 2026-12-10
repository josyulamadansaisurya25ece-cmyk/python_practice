'''boat capacity check
capacity=int(input())
adults=int(input())
children=int(input())
if adults*75+children*30>=capacity:
    print("Boat will Drown")
else:
    print("Boat is stable")'''
    
    
    
    
'''electricity bill calculation
units=int(input())
if units<=200:
    print(units*0.5)
elif units<=400:
    print((units*0.65)+100)
elif units<=600:
    print((units*0.80)+200)
else:
    print((units*1.25)+425)'''
    
    
'''ch=input()
upper=range(65,91)
lower=range(97,123)
number=range(48,58)
symbol=range(33,48)
if ord(ch) in upper: 
    print("Uppercase")
elif ord(ch) in lower:
    print("Lowercase")
elif ord(ch) in number:
    print("Number")
else:
    print(ch)'''


'''reg=int(input())
if reg<100 or reg>200:
    print("Invalid Input")
else:
    grps=reg//4
    print(int(grps))
    print(int(grps))
    print(int(grps))
    print(int(grps)+reg%4)'''
    
    
'''x=int(input())
y=int(input()) 
res=x*y
if res>1000:
    print(x+y)
else:
    print(res)'''
    
    

''';day=int(input())
month=int(input())
year=int(input())
students=int(input())
res=day+month+year
if res%12==0 and students>50 and students<100:
    print("cinema day")
else:
    print("not a cinema day")'''
    
    
'''age=int(input())
weight=int(input())
hemo=float(input())
if age>=18 and weight>=50 and hemo>=5.5:
    print("Eligible")
else:
    print("Not Eligible")   '''



'''quan=int(input())
price=int(input())
total=quan*price
print(total)
if quan>200:
    dis=total*0.2
    withdis=total-dis
    gst=withdis*0.18
    print(gst)
    total=withdis+gst
    print(total)
else:
    gst=total*0.18
    print(gst)
    total=total+gst 
    print(total) '''
    
    
'''i=1
while i<5:
    print(i)
    i+=1 '''

'''print("Madhu")   '''



'''input 5 output 75869...
n=int(input())
a=7
b=5
for i in range(n):
    if i%2==0:
        print(a, end='')
        a += 1
    else:
        print(b, end='')
        b+=1'''


'''x=int(input())
y=int(input())
s=0
i=x
while i<=y:
    s += i
    i += 1
print(s)'''



'''sum of numbers until -1 is entered
s=0
while True:
    n=int(input())
    if n==-1:
        break
    s += n
print(s)'''


'''without using loops
n = int(input())
handshakes = n * (n - 1) // 2
print(handshakes)'''

'''n = int(input())
handshakes = 0
for i in range(1, n):
    handshakes += i

print(handshakes)'''



'''x=int(input())
count=0
for i in range(1,11):
    if x>0:
        count+=1
    else:
        count+=1
print(count)
print(count)'''
 
 
'''sum of positive and negative numbers indivuidually'''   
'''pos_sum=0
neg_sum=0
for i in range(10):
    x=int(input())
    if x>0:
        pos_sum+=x
    else:
        neg_sum+=x
print(pos_sum)
print(neg_sum)'''



'''Armstrong number check'''
'''n=int(input())
temp=n
d=len(str(n))
sum=0
while temp!=0:
    div=temp%10
    sum+=div**d
    temp//=10
if sum==n:
    print("True")
else:
    print("False")'''
    
    
'''arrays'''

'''sum of odd and even numbers in an array'''

'''n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
even=0
odd=0
for i in range(n):
    if list[i]%2==0:
        even+=list[i]
    else:
        odd+=list[i]
print(even)
print(odd)
    '''
    
       
'''maximum value in an array
note: append function is used to store the elements to the list'''

''''n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
print(max(list))
         or
n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
highest=list[0]
for i in range(n):
    if list[i]>highest:
        highest=list[i]
print(highest)'''


'''  sum of all elements in an array'''

'''n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
sum=0
for i in range(n):
    sum+=list[i]
print(sum)'''


'''list comparison of elements in two lists and print same or not same using sum of elements in both lists'''
'''n=int(input())
list_1=[]
list_2=[]
for i in range(n):
    x=int(input())
    y=int(input())
    list_1.append(x)
    list_2.append(y)
sum1=0
sum2=0
for i in range(n):
    sum1+=list_1[i]
    sum2+=list_2[i]

if sum1==sum2:
    print("same")   
else:
    print("not same")'''
    
    
    
'''sorting of elements in an array in ascending order without using in build function sorted() or sort()'''
'''n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
length=len(list)
for i in range(length):
    for j in range(i+1,length):
        if list[i]>list[j]:
            list[i],list[j]=list[j],list[i]
print(list)    '''



'''happy number checker '''
'''n=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
for i in range(n):
    if n ==1:
        print("True")
    if n in list:
        print("false")
    total=0
    while n>0:
        digit=n%10
        total=total+digit*digit
        n=n//10
        n=total
    print("false")'''
    
    
'''insert an element  into an array '''


'''n=int(input())
pos=int(input())
ele=int(input())
arr=[]
for i in range(n):
    x=int(input())
    arr.append(x)
arr=arr[:pos]+[ele]+arr[pos:]
print(arr)'''


'''n=int(input())
pos=int(input())
ele=int(input())
list=[]
for i in range(n):
    x=int(input())
    list.append(x)
list.append(0)
if pos>len(list):
    print("Invalid case")
else:
    for i in range(n,pos,-1):
        list[i]=list[i-1]
list[pos]=ele
print(list)'''



#strings 
'''strings are sequence of chars
example
a= ant
for i in range (a):
    print(i)
    or
for i in range(len(a)):
    print(a[i])'''
    
    
'''whether two strings are equal or not'''
''''n1=input()
n2=input()
if (n1==n2):
    print("same")
else:
    print("not same")'''
    
    
    
'''concatineation'''
'''n1=input()
n2=input()
res= n1+n2
print(res) '''


'''string to upper case '''
'''n1=input()
print(n1.upper())'''



''' using asiic value convert into lower'''
'''s = input()
char = []
for ch in s:
    code = ord(ch)
    if 65 <= code <= 90:  
        char.append(chr(code + 32))
    else:
        char.append(ch)
print(''.join(char))

      or 
      
s= input()
for i in s:
    m= ord(i)+32
    print(char(m),end='')'''
    
    
    
'''without using inbulit functions find the given strings are plaindrome or not '''
'''n=input()
r=""
for i in n:
    r=i+r
if n==r:
    print("Palindrome")
else:
    print("not a Palindrome")  '''
    
    
    
'''sort the given string in alphabetical oreder'''

'''n=list(input()) 
for i in range (len(n)):
    for j in range(i+1,len(n)):
        if n[i]>n[j]:
            n[i],n[j]=n[j],n[i]
print(''.join(n))'''



'''find the alp, no, spaces,symbols'''
'''
x = input()
spaces = 0
symbols = 0
vowels = 0
consonants = 0

for ch in x:
    code = ord(ch)
    if code in (65, 69, 73, 79, 85, 97, 101, 105, 111, 117):
        vowels += 1
    elif:
        consonants += 1
    elif 48 <= code <= 57:
        nums += 1
    elif code == 32:
        spaces += 1
    else:
        symbols += 1
print(spaces)
print(symbols)
print(vowels)
print(consonants)

      or
      
x = input()
st="aeiouAEIOU"
d={"vowels":0,"conso:0","digits:0","wt:0","}
for i in s:
else if (i.isalpha()):
   d["conso"]+=1'''
   
   
   
'''replace lower into upper in sentance'''
'''s = input()
m = ""
for ch in s:
    if 'a' <= ch <= 'z':
        m += chr(ord(ch) - 32)
    elif 'A' <= ch <= 'Z':
        m += chr(ord(ch) + 32)
    else:
        m += ch

print(m)'''



'''count of * and # in a given string '''

'''x= input()
count1=0
count2=0
for i in range(len(x)):
    if x[i]=='*':
        count1+=1
    elif x[i]=='#':
        count2+=1
    else:
        print("invalid input")
if count1>count2:
    print("+1")
elif count1<count2:
    print("-1")
else:
    print("0") '''
    

    

                



'''binary search is aclasical alogoritham that efficietly locates the yarget value with in  sorted array 
search space :
search space is the range of elements where the algorithm looks for the target value
'''
'''def selection_sort(arr,n):
    for i in range(n-1):
        min_index=i
        for j in range(i,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
n=input()
arr=list(map(int,input().split))
selection_sort(arr,n)'''


'''insetion sort is a simple sorting method that divides a list into two parts a part that is alrady sorted and an unsorted part
it then repeatedly selects an item from the unsorted part and places it in its appropriate position with in the sorted part 
this continuous untill the entire list is in the crct order '''


'''def selection_sort(arr,n):
    for i in range(n-1):
        min_index=i
        for j in range(i,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
n=input()
arr=list(map(int,input().split))
selection_sort(arr,n)'''




value=int(input())
list=list(map(int,input().split()))
left=0
right=value-1
i=0
while left<right:
    if list[i]==0:
        left+=1
        i+=1
    else:
        list[i],list[right]=list[right],list[i]
        right-=1
print(list)





































































































































































































































































































































































    


        








            











    
    