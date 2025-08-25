'''Given a list [10, 15, 20, 25, 30], use filter() and a lambda function to extract numbers divisible by
10.'''
l=[10,15,20,25,30]
f=filter(lambda i:i%10==0,l)
print(list(f))
