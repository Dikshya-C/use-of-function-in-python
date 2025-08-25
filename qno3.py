'''4. Write a function book_info(title, author, year) that prints book details.Call the function using
keyword arguments in different orders.'''
def book_info():
    title=input("Enter the title of the book:")
    Author=input("Enter the name of the author:")
    Year=int(input("Enter the year published:"))
    print(f"TITLE:{title}")
    print(f"AUTHOR:{Author}")
    print(f"Year:{Year}")
book_info()


