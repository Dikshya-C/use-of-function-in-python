'''Given a list of numbers [1, 2, 3, 4, 5], use map() and a lambda function to return a new list with
each number doubled.'''
l=[1,2,3,4,5]
def doubler(i):
    return i*2
k=map(doubler,l)
print(list(k))
k=map(lambda i:i*2)
list(k)
print(list(k))
