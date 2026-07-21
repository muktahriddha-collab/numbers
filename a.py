n=int(input("Enter a number :"))#1221
m=n#1221
Rev=0
while n!=0:
    d=n%10          
    Rev=Rev*10+d
    n=n//10

if Rev==m:
    print(m,"is palindrome number")
else:
    print(m,"is not palindrome number")