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
# def show_book(book_list:list)->list:
#     for book in book_list:
#         print(book)
#
# def sort_books(book_list:list,sorted_by:str="year")->list:
#     sorted_books=sorted(book_list,key=lambda book:book[sorted_by])
#     return sorted_books
#
#
#
# book_list=get_book(book_tuple)
# show_book(book_list)
# print("sort")
# sorted_books_year=sort_books(book_list,"year")
# show_book(sorted_books_year)
#
# print("available_books")
# def show_available_books(book_list:list):
#     for book in book_list:
#         if  not book["is available"]:
#             print(book)
# book_list=get_book(book_tuple)
# show_available_books(book_list)




# def sort_students(students):
#     return sorted(students, key=lambda x: (-x['grade'], x['name']))
#
# students = [
#     {"name": "Reza", "grade": 17},
#     {"name": "Sara", "grade": 19},
#     {"name": "Ali", "grade": 17},
#     {"name": "Mina", "grade": 20}
# ]
#
# sorted_students = sort_students(students)
# print(sorted_students)



# def sum_digits_sort(numbers):
#     return sorted(numbers, key=lambda x: (sum(int(d) for d in str(x)), x))
#
# numbers = [91, 23, 14, 101, 55]
# sorted_numbers = sum_digits_sort(numbers)
# print(sorted_numbers)


# def decorator_with_args(func):
#     def wrapper(*args,**kwargs):
#         print(f'{func.__name__}')
#         print(f'{args},{kwargs}')
#         result=func(*args,**kwargs)
#         print(f'{result}')
#         return result
#     return wrapper
# @decorator_with_args
# def add(a,b):
#     return a+b
# result=add(5,3)

# def first_decortaor(number:int):
#   def calculator(func):
#     def wrapper(*args,**kwargs):
#         print(args)
#         print(kwargs)
#         result=func(*args,**kwargs)
#         return result*number
#     return wrapper
#   return calculator
# @first_decortaor(3)
# def add(first_number,second_number):
#     return first_number+second_number
# print(add(1,2))


# def first_decortor(number:int):
#     def decorator(func):
#         def wrapper(*args,**kwargs):
#             print(**kwargs)
#             print(*args)
#             result=func(*args,**kwargs)
#             return result*number
#         return wrapper
#     return decorator
# @first_decortor(2)
# def add(first:int,second:int):
#     return first*second
# print(add(2,3))

# import time
# def time_calculator(function):
#     def wrapper(*args,**kwargs):
#         start_time=time.time()
#         result=function(*args,**kwargs)
#         end_time=time.time()
#         print(f"{function.__name__} execution time:{end_time-start_time}")
#         return result
#     return wrapper
# print("time_calculator".center(50,"-"))
#
# @time_calculator
#
#
# def get_number(size:int):
#     number:int=0
#     while number<size:
#         yield number
#         number+=1

# srat_time=time.time()
# for number in get_number(20):
#     print(number)
# end_time=time.time()
#
# print(end_time-srat_time)
# print("time_calculator".center(50,"-"))
#
#
#
# start_time=time.time()
# for number in range(20):
#     print(number)
# end_time=time.time()
# print(end_time-start_time)


# def factorial(number)->int:
#     if number==0 or number==1:
#         return 1
#     else:
#         return number*factorial(number-1)
# print(factorial(4))


#
# import itertools
# counter=itertools.count(1,3)
#
# for index in range(10):
#     print(next(counter))
#
#
# cycle=itertools.cycle(["a","b","c"])
# for item in range(12):
#     print(next(cycle))
#
# repeater=itertools.repeat("yasin",3)
# for item in repeater:
#     print(item)
#
#
# import itertools
# premier_league_teams: list[str] = [
#  "Arsenal",
#  "Aston Villa",
#  "Bournemouth",
#  "Brentford",
#  "Brighton & Hove Albion",
#  "Chelsea",
#  "Crystal Palace",
#  "evrton",
#  "Fulham",
#  "Liverpool",
#  "Luton Town",
#  "ManchesterCity",
#  "Manchester United",
#  "Newcastle United",
#  "Nottingham Forest",
#  "Sheffield United",
#  "Tottenham Hotspur",
#  "West Ham United",
#  "Wolverhampton Wanderers",
#  "Burnley"
# ]
#
# matches=itertools.permutations(premier_league_teams,2)
# print(f'totla matches:{len(list(matches))}')
#
# for match in matches:
#     print(f'{match[0]},{match[1]}')
# print(f'totla matches:{len(list(matches))}')
#
#
# print("start match".center(50,"-"))
#
# matches=list(itertools.permutations(premier_league_teams,2))
#
# full_matches=[]
# for home,away in matches:
#     full_matches.append((home,away))
#     full_matches.append((away,home))
# for match in full_matches:
#     print(f"{match[0]}/ vs /{match[1]}")
#
#
# import itertools
#
# items=["dembele","lamine","salah"]
# combinations_list=itertools.combinations(items,2)
# for combination in combinations_list:
#     print(combination)
#
# list_1=([1,2,3,4],[5,6,7,8],[9,10,11,12])
#
# result=itertools.chain.from_iterable(list_1)
# print(list(result))
#
# from itertools import groupby
#
# students = [
#  {'name': 'Ali', 'grade': 'A'},
#  {'name': 'Reza', 'grade': 'B'},
#  {'name': 'Sara', 'grade': 'A'},
#  {'name': 'Maryam', 'grade': 'C'},
#  {'name': 'Mohammad', 'grade':"B"}
#     ]
#
# students.sort(key=lambda student:student['grade'])
#
# for grade, group in groupby(students,key=lambda x:x['grade']):
#     print(f'grade:{grade}:{[student["name"] for student in group]}')


# numbers=["demble","salah","yamal"]
# new_numbers=numbers+["abdolah"]
# numbers.append("ghasem")
# print(new_numbers)
# print(numbers)


# number_list=[1,2,3,4,5,6]
# square_list=list(map(lambda number:number**2,number_list))
#
# for number,pow_number in zip(number_list,square_list):
#     print(f"{number}^2:{pow_number}")


# number_list=[5,10,15,20,22,30,35,40,45,50]
# number_filter=filter(lambda number:15<=number<=35 and number%5==0,number_list)
# print(list(number_filter))
# print(list(number_filter))


# def read_user(file_name,size=2):
#     try:
#         with open(file_name,'r')as file:
#           count=1
#           result=file.readline()
#           while result:
#               result+=file.readline()
#               count+=1
#
#               if count==size:
#                   yield result
#                   count=1
#                   result=file.readline()
#     except FileNotFoundError:
#         print("File not found")
# file_name="users.txt"
# for lines in read_user(file_name):
#     print(lines)


# def read_user(file_name):
#     try:
#       with open(file_name,'r')as file:
#         for line in file:
#          print(line.strip())
#
#     except FileNotFoundError:
#         print("File not found")
# file_name="users.txt"
# read_user(file_name)

# import re
# from copy import deepcopy
#
# # دکوراتور کش
# def cache_decorator(func):
#     cache = {}
#
#     def wrapper(sentence, words_list):
#         key = (sentence.lower(), tuple(sorted([w.lower() for w in words_list])))
#
#         if key in cache:
#             print("✅ نتیجه از کش گرفته شد")
#             return deepcopy(cache[key])
#
#         result = func(sentence, words_list)
#         cache[key] = deepcopy(result)
#         return result
#
#     return wrapper
#
# # تابع پاکسازی جمله
# def clean_sentence(sentence):
#     sentence = re.sub(r'[^\w\s]', '', sentence)
#     return sentence.lower()
#
# # تابع شمارش
# @cache_decorator
# def count_words(sentence, words_list):
#     cleaned = clean_sentence(sentence)
#     words = cleaned.split()
#     counts = {}
#
#     for w in words_list:
#         counts[w.lower()] = words.count(w.lower())
#
#     return counts
#
#
# # 🧪 تست
# sentence = "Apple is sweet. I like apple and Apple pie!"
# words_list = ["apple", "sweet", "banana"]
#
# print(count_words(sentence, words_list))
# print(count_words(sentence, words_list))  # این بار از کش برمی‌گرده



# import re
# sentence_name=input("please enter your name:")
#
# def clean_sentence(sentence_name):
#     sentence=re.sub(r'[^\w\s]', '', sentence_name)
#     return sentence.lower()
# cleaned=clean_sentence(sentence_name)
#
# print(cleaned)

# from copy import deepcopy
# import re
#
#
# def cache_decorator(func):
#     cache={}
#
#     def wrapper(sentence,word_list):
#         key=(sentence.lower(),tuple(sorted([w.lower() for w in word_list])))
#
#         if key in cache:
#             return deepcopy(cache[key])
#         result=func(sentence,word_list)
#         cache[key]=deepcopy(result)
#         return result
#     return wrapper
#
# def clean_sentence(sentence):
#     sentence = re.sub(r'[^\w\s]', '', sentence)
#     return sentence.lower()
# @cache_decorator
#
# def count_words(sentence, word_list):
#     cleaned = clean_sentence(sentence)
#     words = cleaned.split()
#     counts = {}
#
#     for w in word_list:
#         counts[w.lower()] = words.count(w.lower())
#
#     return counts
# sentence = "Apple is sweet. I like apple and Apple pie!"
# words_list = ["apple", "sweet", "banana"]
#
#
# print(count_words(sentence,words_list))



from copy import deepcopy
import re

def cashe_decorator(func):
    cashe={}

    def wrapper(sentence,word_list):
        key=(sentence.lower(),tuple(sorted([w.lower() for w in word_list])))

        if key in cashe:
            return deepcopy(cashe[key])
        result=func(sentence,word_list)
        cashe[key]=result
        return result
    return wrapper

def clean_sentence(sentence):
    sentence=re.sub(r'[^\w\s]','',sentence)
    return sentence.lower()

@cashe_decorator

def count_words(sentence,word_list):
    cleaned=clean_sentence(sentence)
    words=cleaned.split()
    count={}
    for w in word_list:
        count[w.lower()]=words.count(w.lower())

    return count
sentence="Apple is sweet. I like apple and Apple pie!"
words_list=["apple", "sweet", "banana"]

import time
start=time.time()
print(count_words(sentence,words_list))
end=time.time()
print(end-start)
print("time".center(50,"-"))
start=time.time()
print(count_words(sentence,words_list))
end=time.time()
print(end-start)



def fib(number:int):
    if number<=1:
        return number
    else:
        return fib(number-1)+fib(number-2)

number=6
result=fib(number)
print(result)

















