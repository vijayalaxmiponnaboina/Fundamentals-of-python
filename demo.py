# *****1.BASICS & VARIABLES*****
# ======SQUARE OF NUMBER======
# n=int(input("Enter any number:"))
# s=n*n
# print("Square of n is",s)
# ======SWAP TWO NUMBERS USING TEMP======
# a=5
# b=10
# temp=a
# a=b
# b=temp
# print(a,b)
# ======SWAP TWO NUMBERS WITHOUT USING TEMP======
# a=5
# b=10
# a,b=b,a
# print(a,b)
# CONVERT TEMPERATURE TO FAHRENHEIT
# C=int(input("Enter temperature IN CELSIUS:"))
# t=(C*9/5)+32
# print("temperature in FAHRENHEIT",t)
# ======DATATYPE OF USER INPUT======
# a=1
# b=3.0
# c="hello"
# print(type(a))
# print(type(b))
# print(type(c))
# ======SUM OF TWO NUMBERS======
# a=int(input("Enter a value:"))
# b=int(input("Enter b value:"))
# add=a+b
# print("Sum of a and b is:",add)
# ======REMAINDER WITHOUT USING %======
# a=int(input("Enter dividend:"))
# b=int(input("Enter divisor:"))
# q=a//b
# r=a-b*q
# print("Remainder is:",r)
# *****2.OPERATORS *****
# # ======CHECK IF A NUMBER IS EVEN OR ODD======
# n=int(input("Enter a number:"))
# if n%2==0:
#     print("EVEN")
# else:
#     print("ODD")
# ======LARGEST USING OPERATOR======
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# largest = a

# if b > largest:
#     largest = b
# if c > largest:
#     largest = c

# print("Largest number is:", largest)
# ======BITWSE======
# a=5
# b=3
# print(a&b)
# print(a|b)
# print(a^b)
# print(~10)
# a=10+++++5
# print(a)
# *****3.CONDITIONAL STATEMENTS*****
# ======POSITIVE,NEGATIVE OR ZERO======
# n=int(input("Enter a number:"))
# if n==0:
#     print("ZERO")
# elif n>0:
#     print("POSITIVE")
# else:
#     print("NEGITIVE")
# ======3 LARGEST======
# a=3
# b=9
# c=1
# if a>b and a>c:
#     print("a is largest")
# elif b>a and b>c:
#     print("b is largest")
# else:
#     print("c is largest")
# ======LEAP YEAR======
# n=int(input("Enter year:"))
# if (n%400==0) or (n%4==0 and n%100!=0):
#     print("leap year")
# else:
#     print("Not leap year")
# ======GRADE SYSTEM======
# marks=int(input("Enter your marks:"))
# if marks>=90:
#     print("A")
# elif 75<=marks>89:
#     print("B")
# else:
#     print("C")
# ======VOWEL OR CONSONANT======
# c=input("Enter a character:").lower()
# if len(c)==1 and c.isalpha():
#     if c in['a','e','i','o','u']:
#         print("vowel")
#     else:
#         print("consonant")
# else:
#     print("Please enter a single alphabet character")
# *****4.LOOPS*****
# ======NUMBERS FROM 1 TO N======
# n=int(input("Enter number:"))
# for i in range(1,n+1):
#     print(i,end=" ")
# n=int(input("Enter any number:"))SUM OF N NUMBERS======
# n=int(input("Enter any number:"))
# total=0
# for i in range(1,n+1):
#     total+=i
# print(total)
# ======MULTIPLICATION TABLE======
# n=int(input("Enter any number:"))
# mul=1
# for i in range(1,11):
#     print(n,"*",i,"=",n*i)
# ======DIGITS IN NUMBER======
# n=12345
# count=0
# while n>0:
#     n//=10
#     count+=1
# print(count)
# ======REVERSE A NUMBER======
# n=12345
# rev=0
# while n>0:
#     d=n%10
#     rev=rev*10+d
#     n//=10
# print(rev)
# *****5.STRINGS*****
# ======REVERSE STRING======
# s="hello"
# a=s[::-1]
# print(a)
# ======CHECK PALINDROME======
# s="madam"
# a=s[::-1]
# if s==a:
#     print("Palindrome")
# else:
#     print("Not palindrome")
# ======VOWELS AND CONSONANTS======
# s="helloworld"
# v=0
# c=0
# l=['a','e','i','o','u']
# for ch in s:
#     if ch in l:
#         v+=1
#     else:
#         c+=1
# print([v,c])
# ======REMOVE SPACES FROM STRING======
# s="a bcd ef"
# result=s.replace(" ","")
# print(result)
# ======LOWERCASE TO UPPERCASE======
# s="hello world"
# result=""
# for ch in s:
#     if 'a'<=ch<='z':
#         result+=chr(ord(ch)-32)
#     else:
#         result+=ch
# print(result)
# *****6.LISTS*****
# ======LARGEST AND SMALLEST ELEMENT======
# l=[1,56,8,22,5,9]
# maxi=max(l)
# mini=min(l)
# print([maxi,mini])
# ======REMOVES DUPLICATES FROM LIST======
# l=[1,2,1,5,8,2]
# li=list(dict.fromkeys(l))
# print(li)
# ======CHECK LIST IS SORTED======
# l=[1,2,3,4,5]
# lst=l==sorted(l)
# print(lst)
# ======MERGE TWO LISTS======
# l1=[1,2,3]
# l2=[4,5,6]
# m=l1+l2
# print(m)
# ======SECOND LARGEST ELEMENT======
# l1=[15,89,100,3,1,100]
# unique_l=list(set(l1))
# unique_l.sort()
# print(unique_l[-2])
# *****TUPLES & SETS*****
# ======LIST->TUPLE======
# l=[1,2,3,4,5]
# t=tuple(list(l))
# print(t)
# ======COMMON ELEMENTS IN LIST USING SET======
# l1=[1,2,3,4,5]
# l2=[2,3,6,7,8]
# print(set(l1).intersection(l2))
# ======ELEMENT EXISTS IN TUPLE======
# my_tuple=(1,2,3,4,5)
# print(1 in my_tuple)
# print(7 in my_tuple)