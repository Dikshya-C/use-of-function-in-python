'''3. Create a function power(base, exponent=2) that returns the result of base raised to the power of
exponent.Demonstrate it with and without the exponent argument.'''

def power_func1():
    num=int(input("Enter the base number:"))
    power=int(input("Enter the power:"))
    result=num**power
    print(f"RESULT USING EXPONENT={result}")
def power_func2():
    num=int(input("Enter the base number:"))
    power=int(input("Enter the power:"))
    result = 1
    for i in range(power):
        result*=num
    print(f"RESULT WITHOUT USING EXPONENT:{result}")
power_func1()
power_func2()


