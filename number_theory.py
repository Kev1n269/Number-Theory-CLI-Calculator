def get_gcd(a, b): 
    if a==0:
        return b
    gcd=get_gcd(b%a,a)

    return gcd

def get_lcm(a, b):
    gcd=get_gcd(a,b)

    return int(a*b/gcd)

def is_prime(n):
    if n < 2: 
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def get_prime_factors(n):
    primes=[]
    sqrt=int(n**0.5)
    for i in range(2,sqrt+1):
        while n%i==0:
            primes.append(i)
            n=int(n/i)
    if n!=1:
        primes.append(n)
    return primes

def modular_exponentiation(base, exp, mod):
    def modular_multiplication(a,b):
        if a==0:
            return 0
        ans=modular_multiplication(int(a/2),b)
        ans*=2
        if a%2==1:
            ans+=b
        
        return ans%mod
    
    if exp==0:
        return 1%mod
    
    ans=modular_exponentiation(base,int(exp/2),mod)
    ans=modular_multiplication(ans, ans)

    if exp%2==1:
        ans=modular_multiplication(ans,base)
    
    return ans

def modular_inverse(a, m):
    if get_gcd(a,m)!=1:
        return -1
    
    def gcd_extended(x,y):
        if x==0:
           return 0,1
        x1=0
        y1=0
        x1,y1=gcd_extended(y%x,x)

        return y1-int(y/x)*x1, x1
    
    ans,_=gcd_extended(a,m)
    ans%=m
    if ans<0:
        ans+=m
    
    return ans

def sieve_of_eratosthenes(limit):
    primes=[]

    for i in range(limit+1):
        primes.append(True)
    
    for i in range(2,limit+1):
        if primes[i]:
            for j in range(2*i,limit+1,i):
                primes[j]=False
    prime_numbers=[]
    for i in range(2,len(primes)):
        if primes[i]:
            prime_numbers.append(i)
    
    return prime_numbers