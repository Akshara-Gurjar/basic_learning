def prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True



def IsPalindrome(n):
    temp=n
    rev=0
    while temp!=0:
        digit=temp%10
        rev=rev*10+digit
        temp//=10
        
    if rev==n:
        return True
    else:
        return False
    