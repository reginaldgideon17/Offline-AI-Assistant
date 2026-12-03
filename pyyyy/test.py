

# def pand(x):
#     origin = x
#     rev = 0
#     while x > 0:
#         digit = x % 10
#         rev = rev *10 + digit
#         x //= 10
        
#     print(rev)
#     if rev == origin:
       
#         print("True")
#     else:
       
#         print("False")


# pand(121)
# pand(123)
values={
        'I' : 1,
        'V' : 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000,
    }
total = 0
for v in values:
        curr = values[v]
        print(v)
        

