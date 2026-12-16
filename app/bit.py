# Mohamine GNAMBRE
def virgule_bit(N):
    bit = 0
    p = 1
    i = 1
    while N == 0:
        break
    while(i < 11):
        N = N * 2
        if N >= 1:
            bit = bit * 10 + 1
            N = N - 1
        else:
            bit = bit * 10
        p = p * 10
        i = i + 1
    return bit / p
    
def entier_bit(N):
    bit = 0
    p = 1
    while (N != 0):
        a = N % 2
        b = N // 2
        bit = bit + a * p
        N = b
        p = p * 10
    return bit

def nombre_bit(N):
    if (N > 0) :
        if N < 1 :
            bit = virgule_bit(N)
        elif N == 1 :
            bit = 1 
        elif isinstance(N, int):
            bit = entier_bit(N)
        elif isinstance(N, float) and N > 1:
            k = int(N)
            bit = entier_bit(k)
            k = N - k
            bit = bit + virgule_bit(k)
    return bit
         
    
        
def bit_virgule(N):
    bit = 0
    i = 0
    N = N * 10000000000
    while(i < 10):
            a = N % 10
            b = N // 10
            k = (1 / (2** (10- i)))
            bit = bit +  a * k
            N = b
            i = i + 1
    return bit

def bit_entier(N):
    bit = 0
    k = 0
    while ( N != 0):
            a = N % 10
            b = N // 10
            bit = bit + a * 2 ** k
            k += 1
            N = b
    return bit


def bit_nombre(N):
    if N > 0 :
            
        if N < 1:
            bit = bit_virgule(N)
            bit = round(bit, 2)
        elif N >= 1 and isinstance (N, int):
            bit = bit_entier(N)
        
        elif N > 1 and  isinstance (N, float)  :
            k = int(N)
            bit = bit_entier(k)
            k = round((N -k) * 10 **10)/10**10
            bit = bit + bit_virgule( k)
            bit = round(bit, 2)
    return bit



def addition_bit(N, M):
    bit = 0
    k = 0
    p = 1
    if N <= M:
        T = M
    else:
        T = N
    while(T != 0):
        a = N % 10
        b = M % 10
        N = N // 10
        M = M // 10
        T = T // 10
        if (k == 0):
            if (a == 1 and b == 0) or (a == 0 and b == 1):
                bit = bit + 1 * p
            elif ( a == 1 and b == 1):
                if ( N == 0 and M == 0):
                    p = p * 10
                    bit = bit + 1 * p
                else:
                    k = 1
        else:
            if (a == 1 and b == 0)or (a == 0 and b ==1):
                #bit = bit + p
                if ( N == 0 and M == 0):
                    p = p * 10
                    bit = bit + p
                else:
                    k = 1
            elif (a == 0 and b == 0):
                bit = bit + p
                k = 0
            else:
                bit = bit + 1 * p
                if ( N == 0 and M == 0):
                    p = p * 10
                    bit = bit + 1 * p
                else:
                    k = 1
        p = p *10
    return bit

def soutration_bit(N, M):
    bit = 0
    k = 0
    p = 1
    i = 0
    if N <= M:
        T = M
    else:
        T = N
    while( T != 0):
        a = N % 10
        b = M % 10
        N = N // 10
        M = M // 10
        T = T // 10
        #print("la valeur de p est :", p)
        if ( k == 0):
            #if ( a == 0 and b == 0) or ( a == 1 and b == 1):
                #bit = bit + p 
            if ( a == 1 and b == 0):
                bit = bit + p
            elif ( a == 0 and b == 1):
                bit = bit + p
                if ( T == 0):
                    p = p * 10
                    bit = bit + p
                else:
                    k = 1
        else:
            if ( a == 0 and b == 0):
                bit = bit + p
                if ( T == 0):
                    p = p * 10
                    bit = bit + p
                else:
                    k = 1
            elif ( a == 0 and b == 1):
                if ( T == 0):
                    p = p * 10
                    bit = bit + p
                else:
                    k = 1
            elif ( a == 1 and b ==1):
                bit = bit + p
                if ( T == 0):
                    p = p * 10
                    bit = bit + p
                else:
                    k = 1
            elif(a == 1 and b == 0):
                k = 0   

        p = p * 10
    return bit  

def multiplication_bit(M, N):
    bit = 0
    i = 1
    while(N != 0):
        a = N % 10
        N = N // 10
        bit = addition_bit(bit,M * a * i)
        i = i * 10
    return bit

def division_bit(M, N):
    if N == 0:
        return "Division par zéro impossible"
    elif M == 0:
        return 0

    M = bit_entier(M) / bit_entier(N)
    bit = nombre_bit(M)
    return bit
# Mohamine GNAMBRE