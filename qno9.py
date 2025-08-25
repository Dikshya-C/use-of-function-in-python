'''Given a list of temperatures in Celsius [36.5, 37.0, 39.2, 35.6, 38.7],convert them to Fahrenheit
using map(),Filter out those above 100°F using filter()'''
l=[36.5,37.0,39.2,35.6,38.7]
def converter(i):
    return (9*i+160)/5
k=map(converter,l)
converted_list = list(k)
print(converted_list)
f=filter(lambda i:i>100, converted_list)
print(list(f))