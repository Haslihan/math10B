#matematiksel işlemler yapabilen bir modüldür
#Nasuha özel olarak teşekkür ederiz
import math

def faktoriyel(sayi):
    carpim = 1
    for i in range(1,sayi+1):
        carpim=carpim*i
    return carpim

def permutasyon(n,r):
    sonuc = faktoriyel(n)/faktoriyel(n-r)
    return sonuc

def ucgeninalanı(h,a):
    sonuc = h*a/2
    return sonuc

def pisagor(a,b):
    sonuc = a**2 + b**2
    return sonuc

def kareninalanı(a,b):
    sonuc = a*b
    return sonuc

def cemberinalanı(r):
    sonuc = math.pi*(r**2)
    return sonuc

def oklidyukseklik (p,k):
    sonuc = math.sqrt(p*k)
    return sonuc

def dogrusalfonksiyon (a,b,x):
    sonuc = a*x+b
    return sonuc