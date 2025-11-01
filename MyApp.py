# import math_operation
from jupyter_server.auth import passwd

from data.python3 import book_list
from data.youtube import result
from math_operation import add,subtract as diff


#id,name,sex,age
# USERS:tuple=((1,"yasin asgari","m",27),(2,"marzie razavi","f",29),(3,"daryoush alavi","m",35),(4,"hoda alavi","f",40))
# print(USERS[1][2])
#
# print("id \t name \t sex \t age")
# for user in USERS:
#     print(user[0],user[1],user[2],user[3],sep="\t")
#
# def print_users(first_user,second_user)-> str:
#     """
#           it show all users
#
#           args:
#           first_users:str the first users
#
#           return:
#           int:count of users
#           """
#
#     print("it is a placeholder")
#     return f"{first_user[1]} {second_user[1]}"
#
# result: str = print_users(USERS[0], USERS[1])
#
# print("result is",result)





# USERS:tuple=((1,"yasin asgari","m",27),(2,"marzie razavi","f",29),(3,"daryoush alavi","m",35),(4,"hoda alavi","f",40))
# print(USERS[1][2])
#
# print("id \t name \t sex \t age")
# for user in USERS:
#     print(user[0],user[1],user[2],user[3],sep="\t")

#     def print_users(second_user,third_user)->str:
#
#        print("they are accepted")
#        return f"{second_user[1]}{third_user[1]}"
#
# result:str=print_users(USERS[2], USERS[3])
# print("result is", result)

# import jdatetime
# now = jdatetime.datetime.now()
#
#
# print("تاریخ فارسی",now.strftime("%y/%m/%d"))

# import random
# # import datetime
# # print("report datetime",datetime.datetime.now())
#
#
# def grouping(user_data,group_list,size=2):
#    groups={}
#    for group in group_list:
#        groups[group]=[]
#
#    print(groups)
# while True:
#     random_id=random.randint(1,4)



#
# def print_info():
#     print("hello world")
# print_info()
#
#
#
#
# # def python_def_keyword():
# #     print("Hello")
# # python_def_keyword()
#
# def sum_key(x,y):
#     return (x+y)
# a=10
# b=20
# result=sum_key(a,b)
# print(f'{a}+{b}=',result)
#
#
#
# def jam(a, b):
#     return a + b
# print(3+1)


# def add(first_number,second_number):
#     """
#        sum of two number
#        args:
#            first_number:int an int number
#             second_number:int,another number
#        returns:
#        return sum
#
#
#     """
#
#
#
#     return first_number+second_number
#
#
# result=add(100,    200)
#
# number_list=[2,3,4,5]
#
# sum_list=sum(number_list)
#
# print(result,sum_list)


# def sum_one(a,b,z):
#     return a+b+z
# a=100
# b=250
# z=300
# result=sum_one(a,b,z)
# print("result is=",result)


# def greet(name:str,message:str)->None:
#     print(f'{message},{name}')
#
# greet("hadi","hello")
# greet("hello","hadi")
# greet("hadi","123")


# def great_none(name:str)->None:
#     print(f"سلام{name}")
# result=great_none("yasin")
# print(result)
#
#
# def great_name(name:str)->str:
#     return f"سلام{name}"
# result=great_name("yasin ")
# print(result)


# import itertools
# import copy
#
# def generate_combinations(words):
#     """یک generator برای تولید ترکیب‌های 2، 3 و 4 کلمه‌ای"""
#     for r in range(2, 5):  # یعنی ترکیب 2تایی، 3تایی و 4تایی
#         for combo in itertools.combinations(words, r):
#             yield list(combo)  # هر ترکیب رو به لیست تبدیل کن
#
# # --- دریافت ورودی ---
# sentence = input("یک جمله یا چند کلمه وارد کنید: ")
#
# # --- استخراج کلمات ---
# words = sentence.split()
# print("\nکلمات استخراج‌شده:", words)
#
# # --- تولید ترکیب‌ها ---
# combinations = list(generate_combinations(words))
# print("\nترکیب‌های تولیدشده:")
# for c in combinations:
#     print(c)
#
# # --- ساخت Copy Shallow و Copy Deep ---
# shallow_copy = copy.copy(combinations)
# deep_copy = copy.deepcopy(combinations)
#
# # --- تغییر در لیست اصلی ---
# combinations[0][0]:str = "maktab"
#
# print("\n--- بعد از تغییر در لیست اصلی ---")
# print("لیست اصلی:", combinations[:5])     # فقط چند مورد اول
# print("Shallow Copy:", shallow_copy[:5])
# print("Deep Copy:", deep_copy[:5])

# def power (number:int, pow:int)->int:
#     return number**pow
#
# action=input("please enter your action:(ادامه,خروج)")
# while action=="ادامه":
#     question = int(input("enter a numer"))
#     question_two = int(input("enter a power"))
#
#     result = power(question, question_two)
#     print(f"{question} ^ {question_two} ={result}")
#     action = input("please enter your action:(ادامه,خروج)")
# else:
#     print("goodbye sicktir")

#
# number:tuple=(2,3,3,5,6,7)
# print(number.count(3))

# def sum_tuple_sequence(numbers):
#     return sum(numbers)
#
# input=(1,2,3,4,5)
# print(sum_tuple_sequence(input))
#
# def sum_tuple_with_args(*args):
#     return sum(args)
#
# result=sum_tuple_with_args(1,2,3,4,5,6)
# print(result)


# def sum_tuple_with_args(*args):
#     total=1
#     for num in args:
#        total+=num
#     print ("sum=",total)
#
#
# sum_tuple_with_args(*range(1,100))

# person:dict={
#     "name":"ali",
#     "age":27,
#     "city":"teh"
# }
#
# print(person)
# print(person["name"])
#
# print("start".center(50,'*'))
# for item in person:
#     print(item,person[item])
#
# print("start".center(50,'*'))
# for (keys,value) in person.items():
#     print(keys,value)
# print("start".center(50,'*'))
#
# print(person.keys())
# print(person.values())
#
#
# if "sccore" not in person:
#     person["sccore"]=223
#
# person.update({"number":223})
#
# print(person.get("sex",0))
# print(person)
#
# print(person.get("city"))

# age =int(input("please enter your age:"))
# def check_age(age):
#     if age<18:
#         return("good by")
#     days=age*365
#     print(days)
#     return days
# print(check_age(age))


# def print_info(name):
#     print(f'hello{name}')
#     return name
# name="yasin"
# print_info(name)

# def show_data(first_name:str,last_name:str):
#     print(f"first_name={first_name},last_name={last_name}")
#     return(first_name,last_name)
# first_name="yasin"
# last_name="asgari"
# print(show_data(first_name,last_name))
#
#
# def show_data(first_name: str, last_name: str) -> tuple[str, str]:
#     print(f"first_name={first_name}, last_name={last_name}")
#     return (first_name, last_name)
# print(show_data(first_name="yasin", last_name="asgari"))

# def return_two_values(item_1,item_2):
#     return item_1,item_2
# item_1,item_2=return_two_values(1,2)
# print(item_1)
# print(item_2)
#
# items:tuple=(66,88)
#
# item_1,item_2=items
# print(item_1)
# print(item_2)

# index=22
# def increment(count,index_one):
#     global index
#     index*=index_one
#     return index
# Index=increment(2,10)
# print(index)


# numbers = list(map(int, input("enter the numbers: ").split()))
#
# answer=[number **2 for number in numbers]
#
# print(numbers)
# print(answer)


# number_1=2
# number_2=3
#
# result=diff(number_1,number_2)
# print(result)
#
# print("next".center(10,'*'))
#
# import math
#
# number=25
# sqrt=math.sqrt(number)
#
# print(sqrt)
#
#
# import math
# number=20
# sqrt=math.sqrt(number)
# print(sqrt)
#
#
# print("next".center(10,"*"))
#
#
# from math_operation import after
# number_1=20
# number_2=10
# result=after(number_1,number_2)
# print(result)

# from datetime import datetime
# my_datetime=datetime(1376,6,15,14,30,20)
# print(my_datetime)
# print("date".center(20,"$"))
#
# import jdatetime
# my_date_persion=jdatetime.date.today()
# print(my_date_persion)
#
# print("date".center(20,"$"))
# import datetime
# my_datetime_english=datetime.date.today()
# print(my_datetime_english)
#
# print("date".center(20,"$"))
#
# import re as regular_expression
#
# name:str=input("enter your name:")
# if regular_expression.search(r"[A-Z]",name) and regular_expression.search(r"\w",name):
#      print(f"{name}is  a great person.")
# else:
#      print(f"{name} is not a great person.")
#
# import sys
# print(sys.path)
# #کمک میکنه تا مسیر ایپورت رو پیدا کنی


# first_number=int(input("first number:"))
# second_number=int(input("second number:"))
#
# result=0
# try:
#     result=first_number/second_number
#     is_success=True
# except ZeroDivisionError:
#     print("sicktir")
#     is_success=False
# finally:
#    print (f"the operation finished {'successfully'if is_success else 'failed'}")
#
# print(f"{first_number}/{second_number}={result}")
#



# def operate():
#     try:
#         first_number = int(input("Enter first number: "))
#         second_number = int(input("Enter second number: "))
#         result: int = first_number / second_number
#         return result
#
#     except ZeroDivisionError:
#         print("Division by zero")
#
#     except TypeError as error:
#         print(f"TypeError: {error}")
#
#     else:
#         print("Operation successful")
#
#     finally:
#         print("End")
#
#
# result = operate()
# print(result)


# from typing import Dict, Any

# person:dict[str, any] = {
#     "name": "Alex",
#     "age": 22,
#     "city": "San Jose",
#     "gas_capacity": 32
# }
#
# print("Person".center(50, "-"))
#
# for field in person:
#     print(f"{field.capitalize()}: {person[field]}")
#
# if "gas_capacity" in person:
#     raise ValueError("گمشو بیرون ")


# def divide(a, b):
#     assert b!=0,"صفر نزن "
#     return a / b
# a=20
# b=0
# print(divide(a,b))

# file_1='users.txt'
#
# file=open(file_1,'r',encoding='utf-8')
#
# for line in file:
#     print(line)
#
# file.close()

#
# try:
#     with open('users.txt','r',encoding='utf-8')as file:
#       content=file.read()
#     print(content)
# except FileNotFoundError:
#     print('file not found')
#
# print("Person".center(50, "-"))
# try:
#     with open('users.txt','r',encoding='utf-8')as file:
#          for line in file:
#            print(line.strip())
# except FileNotFoundError:
#    print('file not found')
#
#
# user_name:str="hadi_main_py"
# full_name:str="hadi farhadi"
#
# print("sting_index".center(50,"-"))
#
# print(user_name[0:4])
# print(full_name[-2])
# print(len(full_name))
#
# print("String concat".center(50, '-'))
# message: str = "Hello " + full_name + "!" # bad performance
# message_with_f_string: str = f"Hello {full_name}!"
# print(message)
# print(message_with_f_string)
#
# user_name_one:str="yasin asgri"
# for letter in user_name_one:
#     print(letter)
# print(f'size of {user_name_one} is {len(user_name_one)}')
#
# print(f"{user_name_one.capitalize()}{user_name_one.upper()}")



# message_str:str="\tyasin asgari     "
# print(f"'{message_str}'{message_str.strip()}'")
#
#
# message_list:str=["message_1","message_2","message_3"]
# message:str=''
#
# for text in message_list:
#     message+=text +" "
#
# print(message)
#
#
# message_with_join=" ".join(message_list)
# print(message_with_join)
#
# print(message[0:len(message)-1] == message_with_join)
#
#
# message="hello {0} how are you?your code is {code}"
#
# print(message.format('yasin',code="324"))
#
#
# name="yasinasgari is good"
#
# count=0
# for letter in name:
#     if letter==" ":
#
#        count+=1
# print(f"the size of name is{count}")
#
# name_list=name.split(" ")
# print(name_list)
#
#
# USERS = ((5, "Nima Rabbani", "Male", 32), (2, "Fatemeh Rajabi", "Female", 28),
#  (3, "Hanieh Bahrami", "Female", 35), (4, "Rashed Ragheb", "Male", 42))


# input_user=[3, "Hanieh Bahrami", "Female", 35]
#
# if USERS[2]==tuple(input_user):
#     print("yes,they are equal")
# else:
#     print("no they are not equal")


# def sort_users(user_tupe):
#     sorted_user=sorted(user_tupe,key=lambda user:user[3])
#     return sorted_user
# print(USERS)
#
# print("sorted_users".center(50,"-"))
#
# sorted_users=sort_users(USERS)
# print(sorted_users)



# first_tuple = (1, "Hello", True)
# second_tuple = (2, "Hello", False)
#
# if first_tuple >= second_tuple:
#
#     print("First tuple >= second tuple")
#
# else:
#     print("sik")
#
#     print(ord('z'),ord('b'))


# first_tuple = (1, "Hello", True)
# second_tuple = (1, "Hallo", True)
#
# if first_tuple >= second_tuple:
#     print("First tuple >= second tuple")


# numbers:list[int]=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
#
# square_tuple=tuple((number,number**2)for number in numbers)
# for (number,pow_number)in square_tuple:
#     print(f'{number}:{pow_number}')

# person: dict[str, any] = {
#  "name": "Ali",
#  "age": 30,
#  "city": "Tehran"
# }
#
# print(person.get("country","iran"))
#
# person["country"]="iran"
#
# del person["city"]
#
# print(person)


# user: dict = {
#  "username": "ali_azimi",
#  "email": "ali_azimi@example.com",
#  "password": "123456",
#  "profile": {
#  "first_name": "Ali",
#  "last_name": "Azimi",
#  "age": 33,
#  "sex": "male",
#  }
# }
#
# for key in user:
#     print(key,user[key])
#
# print("user".center(50,"_"))
# for key,value in user.items():
#     print(key,value)



# print("Counting letters in a string".center(50, "-"))
#
# input_str:str=input("enter a vocabalery")
#
# letters_count={}
#
# for letter in input_str:
#     letters_count[letter]=letters_count.get(letter,0)+1
#
# for (key,value)in letters_count.items():
#     print(f'{key}:{value}')


# number_list=[1,2,3,4,5,6,7,8,9,9]
#
# squre_dict={number:number *2+number for number in number_list}
#
# for (key,value)in squre_dict.items():
#     print(f"{key}:{value}")



# gold_data = [
#  [1954.32, 1956.78, 1953.15, 1957.24],
#  [1956.78, 1958.45, 1955.62, 1959.83],
#  [1958.45, 1957.23, 1956.11, 1959.02],
#  [1957.23, 1955.67, 1954.89, 1958.15],
#  [1955.67, 1953.42, 1952.18, 1956.34],
#  [1953.42, 1956.89, 1952.75, 1957.45],
#  [1956.89, 1959.34, 1955.92, 1960.27]
# ]




# print(gold_data[0][0])
# low_list=[row[2] for row in gold_data]
# high_list=[row[3] for row in gold_data]
# # print("low price".center(25)+"|"+"high price".center(25))
# # for low in low_list:
# #     for low in low_list:
# #         print(f"{low:.2f}")
# #
# #     for high in high_list:
# #       print(f"{high:.2f}")
#
# print("low price".center(25) + " | " + "high price".center(25))
# print("-" * 55)
# for low, high in zip(low_list, high_list):
#         print(f"{low:<25.2f} | {high:<25.2f}")



# first_name_list = ["Hadi", "Mahdi", "Hamid", "Sara", "Shahla", "Roya"]
# last_name_list = ["Farhadi", "Rajabi", "Sadri", "Sorian", "Ahmadi", "Dehghan"]
#
# full_name_list:list=[" ".join([first_name,last_name])for first_name,last_name in zip(first_name_list,last_name_list)]
# print(full_name_list)

# empty_set:set=set()
# print(empty_set)
# number_set= {1,2,3,4,5,5,6,7,9,3,10,6,7,8,9,10}
# print(number_set)
#
#
# number_set_1:set= {1,2,3,4}
# number_set_2:set= {1,2,3,4}
# print(number_set_1==number_set_2)
#
# for number in number_set_1:
#     print(number)
#
# number_set_1.add(10)
# print(number_set_1)


# number_list: list = [1, 3, 3, 8, 9, 4, 5, 7, 4, 3]
#
# number_set:set=set(number_list)
# number_list_without_duplicate:list=(number_set)
# print(number_list_without_duplicate)
#

# first_number_set:set={1,2,3}
# second_number_set:set={3,4,5}
#
# print(f"first_number_set:{first_number_set}")
# print(f"second_number_set:{second_number_set}")
#
# print("union".center(50,"-"))
#
# print(first_number_set.union (second_number_set))
# print("intersection".center(50,"-"))
#
# print(first_number_set.intersection (second_number_set))
#
# print("difference".center(50,"-"))
#
# print(second_number_set.difference(first_number_set))

#
# name_set: set = set()
# name_set.add("John")
# name_set.add("Erfan")
# name_set.add("Leila")
# name_set.add("Ali")
# name_set.add("Vahid")
# name_set.add("karin")
# print("Names".center(50, "-"))
# for (index, name) in enumerate(name_set, start=1):
#  print(f"{index} {name}")
# print("in operator".center(50, "-"))
# if "Hadi" in name_set:
#  print(f"Where are you now, Hadi?")
# student_set: set = {"Erfan", "Leila", "Vahid"}
# print("Subset".center(50, "-"))
# print(f"{student_set.issubset(name_set)}")
# print("Remove".center(50, "-"))
# name_set.remove("Hadi")
# print(name_set)
# print("Index".center(50, "-"))
# print(name_set[0]) # Error


# numbers: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# result: set[int] = {number**2 for number in numbers if number % 2 != 0}
# print("Set comprehension".center(50, "-"))
# print(result) # output: {1, 9, 25, 49, 81}
#


# print("all function".center(50, "-"))
# number_list: list = [ 1, 2, 3, 4]
# print(all(number_list))
# message_seen_list: list = [True,25, False, False, True]
# print(any(message_seen_list))


# point_list = [5, 2, 8, 1, 9, 3]
#
# result=list(reversed(sorted((point_list))[:6]))
#
# print(result)
#

# first_number=28
#
# print(id(first_number))
#
# first_number+=3
# print(id(first_number))
#
#
# number_list=[1,2,3,4]
# print(id(number_list))
# number_list[0]=5
# print(id(number_list))
#
#
# def change_values(number:int,item_list:list):
#     number+=3
#     item_list.append(124)
#
#     return number
# print(first_number)
# print(number_list)
#
# first_number=change_values(first_number,number_list)
# print(first_number)
# print(number_list)



# phones = {
#     "Ali": "0912",
#     "Sara": "0935",
#     "Yasin": "0990"
# }
#
# print(phones["Yasin"])


import copy
# numbers: list = [1, 2, 3, [4, 5, 6]]
# print("numbers".center(30, "-"))
# print(numbers)
# numbers_copy: list = numbers
# print("numbers_copy".center(30, "-"))
# print(numbers_copy)
# print("Copy a list with assignment".center(50, '-'))
# numbers_copy.append((1, True))
# print(numbers)
# print(numbers_copy)




# numbers:list=[1,2,3,[4,5,6]]
# print("numbers".center(50,'-'))
# print(numbers)
# numbers_copy:list=numbers
# print("numbers_copy".center(50,'-'))
# print(numbers_copy)
# print("numbers_copy".center(50,'-'))
# numbers_copy.append((2,True))
# print(numbers)
# print(numbers_copy)
# print("numbers_copy".center(50,'-'))
#
# numbers_copy_diff=numbers_copy.copy()
#
# numbers_copy_diff.append("thank you")
#
# print(numbers)
# print(numbers_copy_diff)
#
# #
#
#
# import copy
# numbers: list = [1, 2, 3, [4, 5, 6]]
# print("numbers".center(30, "-"))
# print(numbers)
# numbers_copy: list = numbers
# print("numbers_copy".center(30, "-"))
# print(numbers_copy)
# print("Copy a list with deepcopy method".center(50, '-'))
# numbers_copy_with_copy_module: list = copy.deepcopy(numbers)
# numbers_copy_with_copy_module.append("Thank you")
# numbers_copy_with_copy_module[3].append(3.5)
# print(numbers)
# print(numbers_copy_with_copy_module)







# id, title, author, publish date, gener, available
# book_tuple= (
#     (1, "شازده کوچولو", "آنتوان دو سنت اگزوپری", 1943, "داستان", True),
#     (2, "1984", "جورج اورول", 1949, "علمی-تخیلی", True),
#     (3, "ثروت ملل", "آدام اسمیت", 1776, "اقتصاد", False),
#     (4, "انسان خردمند", "یووال نوح هراری", 2011, "تاریخ", True),
#     (5, "کیمیاگر", "پائولو کوئلیو", 1988, "داستان", True),
#     (6, "صد سال تنهایی", "گابریل گارسیا مارکز", 1967, "داستان", False),
#     (7, "هری پاتر و سنگ جادو", "جی. کی. رولینگ", 1997, "فانتزی", True),
#     (8, "نبرد من", "آدولف هیتلر", 1925, "تاریخ", True),
#     (9, "پدر پولدار پدر بی‌پول", "رابرت کیوساکی", 1997, "اقتصاد", True),
#     (10, "دیوان حافظ", "حافظ شیرازی", 1390, "شعر", True)
# )

# def get_book(book_tupe)-> list:
#     books=[]
#     for book in book_tupe:
#         books.append({
#             "id": book[0],
#             "title": book[1],
#             "author": book[2],
#             "year": book[3],
#             "isbn": book[4],
#             "is available": book[5]
#
#
#         })
#
#     return books
#
# def show_books(book_list:list)->list:
#     for book in book_list:
#      print(book)
#
# def sort_books(book_list:list,sort_by:str="year",reverse=True)->list:
#     sorted_books=sorted(book_list,key=lambda x: x[sort_by],reverse=reverse)
#     return sorted_books
#
#
# book_list=get_book(book_tupe)
# show_books(book_list)
# book_list = get_book(book_tupe)
#
# print("مرتب‌سازی بر اساس سال:")
# sorted_by_year = sort_books(book_list, "year", reverse=False)
# show_books(sorted_by_year)


# def get_book(book_tuple)->list:
#     books=[]
#     for book in book_tuple:
#         books.append({
#             "id": book[0],
#             "title": book[1],
#             "author": book[2],
#             "year": book[3],
#             "isbn": book[4],
#             "is available": book[5]
#         })
#     return books
# def show_book(book_lits:list)->list:
#     for book in book_list:
#         print(book)
#
# book_list=get_book(book_tuple)
# show_book(book_tuple)

# def say_hello_to_world():
#     print("Hello, world!")
#
# say_hello_to_world()

# def calculate(first_number:int,second_number:int)->tuple:
#     sum_result=first_number+second_number
#     diff_result=first_number-second_number
#     return sum_result,diff_result
#
# result=calculate(1,2)
# # sum_result,diff_result=result
# # print(sum_result)
# # print(diff_result)
#
# def add(first_number,second_number):
#     return first_number+second_number
#
# def add_and_print(func,first_number,second_number):
#     result=func(first_number,second_number)
#     print(f'{first_number} + {second_number} = {result}')
#
# add_and_print(add,1,2)
#
#
#
# def greet(name,age):
#     return f'hello {name}, your age is:{age}'
#
#
#
# result=greet(input('what is your name?'),input('what is your age?'))
# print(result)


# x=[1,2,3]
# y=x
# y.append(4)
# print(x)
#
#
# print(bool(0),bool([]),bool(" "))
#
# for i in range(2,10,3):
#     print(i,end='')

# a=[1,2,3]
# b=a.copy()
# b.append(4)
# print(len(a),len(b))

# def f(x,y=5):
#     return x+y
# result=f(3)
# print(result)

# s={1,2,2,3,1,3}
# print(s)


# def list_number(number):
#    result= {'A':[],'B':[],'C':[],}
#    for grade in number:
#         if grade>17:
#             result['A'].append(grade)
#         elif 12 <= grade <= 17:
#             result['B'].append(grade)
#         else:
#             result['C'].append(grade)
#    return result
# grades = [10, 15, 18, 20, 13, 8]
# number= list_number(grades)
# print(number)



# grades = [10, 15, 18, 20, 13, 8]
#
# def list_numbers(number):
#     result={"a":[],"b":[],"c":[]}
#     for grade in number:
#         if grade >17:
#             result['a'].append(grade)
#         elif 12 <grade<17:
#             result['b'].append(grade)
#         else:
#             result['c'].append(grade)
#     return result
# grade=list_numbers(grades)
# print(grade)
#
#
# numbers=[1,2,3,4,5]
# squared=list(map(lambda x: x ** 2, numbers))
# print(squared)


# words=["banana","apple","orange","data","centerii","office"]
# sorted_words=sorted(words,key=lambda x:len(x),reverse=True)
# print(sorted_words)

# pairs=[(1,5),(3,2),(2,8)]
#
# sorted_pairs=sorted(pairs,key=lambda x:sum(x))
# print(sorted_pairs)


# char_list:list[str]=["a","b","c","d","e","f","a","b","c","d","e","f"]
#
# ord_number_list:list[int]=list(map(ord,char_list))
#
# print(char_list)
# print(ord_number_list)
#
# for (letter,ordintal)in zip(char_list,ord_number_list):
#     print(letter,ordintal)
#

# numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
#
# def is_even(number):
#     return number%2==0
# print("filter even number".center(50,'-'))
#
# even_numbers=filter(is_even,numbers)
# print(list(even_numbers))
#
#
#
# even_numbers=filter(lambda number:not number%2,numbers)
# print(list(even_numbers))


# numbers=[10,15,20,25,32,35,40]
# filttered=filter(lambda number:15 <= number <= 35 and number%5==0,numbers)
#
# print(list(filttered))


# numbers=[1,2,3,4,5,6,7,8,9,10]
#
# result=map(lambda x:x**2,filter(lambda number:number%2,numbers))
# print(numbers)
# print(list(result))
#
# from functools import reduce
#
# number:int=6
#
# number_placeholder=number
#
# multy=1
#
# while number>0:
#     multy*=number
#     number-=1
# print(f'{number_placeholder}! = {multy}')
#
# number_fact_list=range(1, number +1)
# factorial_list=reduce(lambda first_number,second_number:first_number * second_number,number_fact_list)
#
# print(factorial_list)


# from functools import reduce
# number:int=6
#
# # number_holder=number
# #
# # first=1
# #
# # while number>0:
# #     first*=number
# #     number -= 1
# # print(f"{number_holder}!={first}")
#
# number_range=range(1,number+1)
# factorial_list=reduce(lambda x,y:x*y,number_range)
# print(factorial_list)


# number_list=[1,2,3,4,5,6]
#
# def get_number():
#     index=0
#     number=number_list[index]
#     index+=1
#     return number
# print(get_number())
#
#
# print("number".center(50,"-"))
#
# def get_number_with_yield():
#     index=0
#     number=number_list[index]
#     index+=1
#     yield number
#     number = number_list[index]
#     index += 1
#     yield number
#     number = number_list[index]
#     index += 1
#     yield number
#     number = number_list[index]
#     index += 1
#     yield number
# number_generator=get_number_with_yield()
# print(next(number_generator))
# print(next(number_generator))
# print(next(number_generator))
# print(next(number_generator))


# def number_generator(n):
#     i=0
#     while i<n:
#         yield i
#         i+=1
# for number in number_generator(20):
#     print(number)
#
# print("number".center(50,"-"))
# def indefinite_generator():
#     index=0
#     while True:
#         index+=1
#         yield index
# inf_generator=indefinite_generator()
# for index in range(20):
#     print(next(inf_generator))

# import time
# def get_numbers(size:int)->list:
#     number:int=0
#
#     while number<size:
#         yield number
#         number+=1
# start_time=time.time()
# for number in get_numbers(10):
#     print(number)
#
# end_time=time.time()
#
# print(end_time-start_time)
#
# print("time".center(50,"_"))
#
# start_time=time.time()
# for number in range(10):
#     print(number)
# end_time=time.time()
# print(end_time-start_time)


# def simple_decorator(func):
#     def wrapper():
#         print("befor function")
#         func()
#         print("after function")
#     return wrapper
#
# # def add():
# #     print(f"add")
# #
# #
# # decorator_result=simple_decorator(add)
# # decorator_result()
#
# @simple_decorator
# def add():
#     print(f'add')
# add()
#




# def simple_decorator(func):
#     def wrapper():
#         print("befor")
#         func()
#         print("after")
#     return wrapper
#
# # def say_hello():
# #     print("hello")
# # func=simple_decorator(say_hello)
# # func()
#
#
# @simple_decorator
# def say_hello():
#     print("hello")
# say_hello()


def decorator_with_args(func):
    def wrapper(*args,**kwargs):
        print(f'{func.__name__}')
        print(f'{args},{kwargs}')
        result=func(*args,**kwargs)
        print(f'{result}')
    return result
@decorator_with_args
def add(a,b):
    return a+b
result=add(5,3)