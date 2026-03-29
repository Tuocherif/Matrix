# coding : utf-8
# This is a sample Python script.

"""Date : 15/03/2022
       Project name : Matrix
       Creator : TUO Cherif
       Aim : Learn the basis of Python.

       processing"""

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('Cherif')
#     print_hi('Jennifer')
#
#     # \t : tabulation
#     print("Bienvenue dans \n\tla Matrix!!")

"""Date : 28/03/2022
       Project name : Matrix
       Creator : TUO Cherif
       Aim : Learn the basis of Python.

       processing"""

"""Variables"""

# agePerson = 15
# namePerson = "Doe"
# prixHT = 145.26
# continueGame = True
#
# print("The type of agePerson is :", type(agePerson))
# print("The type of namePerson is :", type(namePerson))
#
# print("agePerson contains :", agePerson, ".")
#
# text = "The age of the person is {} and the price without taxes is ${}."
# print(text.format(agePerson, prixHT))
# # .format for concatenation
# print("The age of the person is {} and the price without taxes is ${}.".format(agePerson, prixHT))
#
# nameGamer = input("Choose a name of gamer :")
#
# print("Welcome", nameGamer)
#
# """Functions :
# int(), float(), str(), bool() permit to cast a data e.g convert"""
#
# priceWT = input("Enter a price without taxes :")
# # input consider all entries as string, so we need to cast the variable
# priceWT = int(priceWT)
#
# priceATC = priceWT + (priceWT * 20 / 100)
#
# print("Price ATC =", "$", priceATC)
#
# """Operators : +, -, *, /, % """


# Conditions
# numb = 14 % 2
# if numb == 0:
#     print("numb is pair.")
# else:
#     print("numb is impair")
#
# id = "Jason"
# pswd = "pswd789"
#
# print("Interface de connexion")
#
# user_id = input("Enter your username :")
# user_pswd = input("Enter your password :")
#
# if (user_id == id) & (user_pswd == pswd):
#     print("You are connected. \nWelcome", user_id)
# else:
#     print("Username or Password incorrect!!!")
#
# if user_id == id and user_pswd == pswd:
#     print("You are connected. \nWelcome", user_id)
# else:
#     print("Username or Password incorrect!!!")

# letter = "t"
#
# if letter in "aeiouy":
#     print("It's a vowel.")
#
# if letter not in "aeiouy":
#     print("It's a consonant.")
#
# age2 = 25
#
# if age2 == 18:
#     print("You're just major.")
# elif age2 == 50:
#     print("You have 50 years old.")
# else:
#     print("You have", age2, "years old.")
#
# gameLoading = True
#
# if not gameLoading:
#     print("Game has been left.")
# else:
#     print("Game is running.")
#
# age = input("Enter your age:")
# age = int(age)
#
# if 0 < age <= 100:
#     print("Age valid.")
# else:
#     print("Age invalid!!!")

# Loops : while / for

# cpt = 0
#
# while cpt < 5:
#     print("Loop", cpt)
#     cpt += 1
#
# game_Loading = True
#
# while game_Loading:
#     choicesMenu = input(">")
#
#     if choicesMenu == "repeat":
#         continue
#         # 'continue' Back to the beginning
#     elif choicesMenu == "quit":
#         break
#     elif choicesMenu == "hello":
#         print("Hello :)")
#     else:
#         print("Command unreachable!!!")
#
# print("Bye...")
#
# sentence = "Hello world :)!!"
#
# for letter in sentence:
#     print(letter)

# Functions
# print("Hello world :)")
#
# age = input("Enter your age: ")
# age = int(age)
#
# print("You have {} years old.".format(age))
#
#
# def say_hello():
#     print("Hello world :)")
#
#
# say_hello()
#
#
# def say(name_person ="Tom", message="Hello!"):
#     print("{} : {}".format(name_person, message))
#
# say("Cherif", "Hello")
# say("Jennifer", "Hi")
#
#
# def show_inventory(*list_items):
#     for item in list_items:
#         print(item)
#
#
# show_inventory("arc")
# show_inventory("mana potion", "cape of red dragon", "sword")
#
#
# def calculate_sum(number1, number2):
#     return number1 + number2
#
#
# print(calculate_sum(5, 8))
#
#
# def compare(number3, number4):
#     if number3 > number4:
#         return number3
#     elif number3 < number4:
#         return number4
#     else:
#         return "Equality"
#
#
# print(compare(8, 5))

# Lambda function

# coucou = lambda: print("Hello")
#
# coucou()
#
# ATI = lambda priceWT: priceWT * (1+20/100)
#
# print(ATI(45))
#
#
# # Modularity
# # import math
# # result = math.sqrt(100)
#
# from math import *
#
# result = sqrt(100)
# print(result)
#
# sinus = sin(100)
# print(sinus)
#
# import os
#
# os.system("clear")
#
# from Includes import player_module
#
# player_module.speak("Cherif", "Hello word!")
# player_module.bye()

# Management of Exceptions
#
# age = input("Enter your age:")
#
# try:
#     age = int(age)
# #   print("You have", age, "years old.")
#
# except:
#     print("Invalid age!!!")
# else:
#     print("You have", age, "years old.")
# finally:
#     print("END OF PROGRAM...")
#
# number1 = 152
# number2 = input("Enter a divisor:")
#
# try:
#     number2 = int(number2)
#     print("Result = {}".format(number1/number2))
# except ZeroDivisionError:
#     print("You can't divide by 0!!!")
# except ValueError:
#     print("You must enter a number!!!")
# else:
#     print("Congratulations, you enter a valid divisor!")
# finally:
#     print("END OF PROGRAM...")
#
# # Raise a exception
#
# try:
#     age = input("Enter your age :")
#     age=int(age)
#
#     if age < 25:
#         raise ZeroDivisionError("My exception")
# except ZeroDivisionError:
#     print("My exception has been catch!")

# Assertion

# try:
#      age = input("Enter your age :")
#      age = int(age)
#
# # assert : What we expect.
#      assert age < 25
# except AssertionError:
#     print("I caught the exception!!!")
#

# POO

# print("Program loading...")
#
# person1 = humanClass.Human("Dani", 45)
# person2 = humanClass.Human("Claver")
#
# print("Surname of person1 is {}".format(person1.surname))
# print("Age of person1 is {}".format(person1.age))
#
# print("Surname of person2 is {}".format(person2.surname))
# print("Age of person2 is {}".format(person2.age))
#
# person1.surname = "Lino"
# print("The new surname of person1 is {}".format(person1.surname))
#
# print("The number of persons is {}".format(humanClass.Human.number_human))
#
# person1.speak("Hello world! :)")
#
# print("The actual planet of humans is {}".format(humanClass.Human.location))
#
# humanClass.Human.change_Planet("Mars")
#
# print("The new planet of humans is {}".format(humanClass.Human.location))
#
# humanClass.Human.Definition()
#
# person2.age = -9
# print("New Age of person2 is {}".format(person2.age))
#
# del person2.age
# print("New Age of person2 is {}".format(person2.age))
#
# help(humanClass.Human)
#
# person3 = humanClass.Human("Christ", 1)
#
# print("Surname of person3 is {}".format(person3.surname))
# print("Age of person3 is {}".format(person3.age))


# See PyCharm help at ://www.jetbrains.com/help/pycharm/

# v1 = Vehicle("F22 Raptor", 5200)
# print(v1.model)
#
# v2 = Jaguar("Tornado", 54, 500)
# v2.move()
# print(v2.power, "cv")
#
# rft = Rift("Eburnie Flyer", 45, "Plasma")
# rft.move()
# print(rft.power_Type)
#
# # Check if object belong to a class defined
# print(isinstance(rft, Rift))
#
# if issubclass(Rift, Vehicle):
#     print("Rift inherit of Vehicle.")
# Multiple legacy class xxx(m,j,f)

# Strings

# help(str)

#   A method of string works on a copy and not on the original

# my_string = "Hello world"
#
# my_string = my_string.capitalize()
#
# print(my_string)

"""Date : 29/03/2022
       Project name : Matrix
       Creator : TUO Cherif
       Aim : Learn the basis of Python.

       processing"""

# Lists

# Create list

# inventory = list()
#
# inventory1 = [1, 9, 'car']
#
# inventory2 = [1, 9, 'car'] * 10
#
# inventory3 = range(20)  # List of 0 to 19

# i = 0
#
# while i < len(inventory3):
#     print(inventory3[i])
#     i += 1

# for value in inventory3:
#     print(value)

# inventory4 = ["arc", "sword", "shield", "arrow", "spear"]

# Look over the list
# for value in inventory4:
#     print(value)

# print(inventory4[:])  # Print all the items of the list

# print(inventory4[:2])  # Print the first 2 items of the list
#
# print(inventory4[3:])  # Print the last items of the list beginning by index 3
#
# print(inventory4[-3])  # Print the third item of the list beginning by the end
#
# print(inventory4[2: 4])  # Print the items on index 2 and 3 of the list

# inventory4[2] = "iron shield"
# print(inventory4[:])  # Print all the items of the list
#
# inventory4[:2] = ["iron shield"]  # Modify the first 2 items
# print(inventory4[:])  # Print all the items of the list
#
# inventory4[:2] = ["iron shield"] * 3  # Modify the items beginning by index 0 to index 2
# print(inventory4[:])  # Print all the items of the list
#
# inventory4[:] = ["iron shield"] * len(inventory4) # Modify all the items
# print(inventory4[:])  # Print all the items of the list

# search for an item of the list

# if "shield" in inventory4:
#     print("I own a shield.")
# else:
#     print("I don't own a shield.")

# Methods

# inventory5 = []
#
# print(inventory5[:])
#
# inventory5.append("Arc") # Add an object at the end of the list
# print(inventory5[:])
#
# inventory4.insert(1, "Potion")
# print(inventory4[:])
#
# inventory4.remove("arc")
# print(inventory4[:])
#
# del inventory4[1]
# print(inventory4[:])
#
# print("Index :", inventory4.index("shield"))

# inventory4.sort()
# print(inventory4[:])
#
# inventory4.reverse()
# print(inventory4[:])
#
# print("Number of potion", inventory4.count("sword"))
#
# # inventory4.clear()
# # print(inventory4[:])
#
# # Transform a string to a list
# chain = "Hello the world !"
# chain = chain.split(" ")
#
# print(chain)
#
# sentence = " ".join(chain)
# print(sentence)
#
# # To copy a list
#
# copy_of_list = copy.deepcopy(inventory4)
#
# copy_of_list.append("cask")
#
# print("copy_of_list", copy_of_list[:])
# print("inventory4", inventory4[:])
#
# # Fusion of list
# # inventory1.extend(inventory3)
#
# inventory1 += inventory3 # concatenation
# print("inventory1", inventory1[:])

# Tuples
# Tuples are immutables
# for value in enumerate(inventory4):
#     print(value)

# for index, value in enumerate(inventory4):
#     print("Item of index {} -> {}".format(index, value))

# my_tuple = ()
#
# print(type(my_tuple))
#
# my_tuple = (45,)  # or my_tuple = 45,
# print(type(my_tuple))
#
# my_tuple = (45, 58)  # or my_tuple = 45,
# print(my_tuple[0])  # Access at an element
#
# # multiple affectation
#
# number1, number2 = (45, 64)
#
# print(number1)
# print(number2)
#
# number1 = 89
# print(number1)
#
#
# # Multiple return of function
#
# def get_player_position():
#     posX = 148
#     posY = 35
#
#     return (posX, posY)
#
#
# coordX = 0
# coordY = 0
#
# print("Position of the player : {}/{}".format(coordX, coordY))
#
# coordX, coordY = get_player_position()
#
# coordX = 48
# coordY = 79
#
# print("Position of the player : {}/{}".format(coordX, coordY))

# Dictionaries == Associative table in PHP
# No order
# Key maybe any object
# dico = {"surname": "Cherif", "Cat": "It's a feline"}  # the key is 'surname'
#
# print(dico["surname"])
#
# # adding
#
# dico["dog"] = "Mammal, Best friend of Human"
#
# print(dico)
#
# # Deletion
#
# # value_deleted = dico.pop("Cat")
# # print(dico)
# # print(value_deleted)
# #
# # del dico["dog"]
# # print(dico)
#
# # Existence of key
#
# print(dico.keys())
#
# if "dog" in dico:
#     print("Yes")
# else:
#     print("No")
#
# # Look over
#
# for value in dico.values():
#     print(value)
#
# for key, value in dico.items():
#     print("Key : {} -> value : {}".format(key, value))
#
# # Copy
#
# dico2 = dico.copy()
#
# print(dico2)
#
# dico2["ok"] = "ok"
#
# print(dico2)
#
#
# # ** Named parameters to obtain dictionary
# # * : several parameters
# def my_function(**parameters):
#     print(parameters)
#
#
# my_function(p=456, na="blabla")

# Manipulation of Files

"""

Opening

Opening modes :
- r (read only)
- w (writing with replacing)
- a (writing with adding at the end of the file)
- x (read and write)
- r+ (read/write in the same file)

"""

# file = open("datas.txt", "r")
#
# line = file.readline()
# print(line)
#
# rest = file.readlines() # The rest of file
# print(rest)
#
#
# file.close()

# with open("datas.txt", "r") as file:
#     content = file.read()
#     print(content)
#
# if file.closed:
#     print("File closed")
# else:
#     print("File still opened")

# Writing

# with open("datas.txt", "w") as file:
#     number = 15
#     file.write(str(number))
#     file.write("\nHello world !!")
#     file.write("\nI live in Earth :)\n")
#
# # Save an instance in binary (wb) mode with pickle
#
# # p1 = Player("Leiri", 45)
# # p1.whois()
#
# # with open("player.data", "wb") as fileObject:
# #     record = pickle.Pickler(fileObject)
# #     record.dump(p1)
#
# with open("player.data", "rb") as fileObject:
#     get_record = pickle.Unpickler(fileObject)
#     playerOne = get_record.load()
#
# playerOne.whois()

# tkinter : system of windows/ widget / GUI

# from tkinter import *

# import tkinter
#
# mainapp = tkinter.Tk()  # Tk is the constructor of tkinter
# mainapp.title("Matrix")
# mainapp.geometry("800x600+550+220")  # center the windows


# mainapp.minsize(640,480)
# mainapp.maxsize(1280,720)
# mainapp.resizable(width=False, height=True)
# mainapp.positionfrom("user")

# Center the windows

# position_X = (width_screen // 2) - (width_window // 2)
# position_Y = (height_screen // 2) - (height_window // 2)

# screen_x = int(mainapp.winfo_screenwidth())
# screen_y = int(mainapp.winfo_screenheight())
# window_x = 800
# window_y = 600
#
# posX = (screen_x // 2) - (window_x // 2)
# posY = (screen_y // 2) - (window_y // 2)
#
# geo = "{}x{}+{}+{}".format(window_x, window_y, posX, posY)
# mainapp.geometry(geo)

# The widgets

# Label

# label_welcome = tkinter.Label(mainapp, text="Welcome everyone :)")

# Print the parameters
# print(label_welcome["text"])
# print(label_welcome.cget("text"))

# Modification

# label_welcome["text"] = "New message"

# label_welcome.configure(text="New message")

# Message
# message_welcome = tkinter.Message(mainapp, text="Welcome everyone :)")
#
# message_welcome.pack()  # Position

# Input
# entry = tkinter.Entry(mainapp, width=50, show="*", exportselection=False)
#
# entry.pack()  # Position

# Button

# def hello():
#     print("Hello on terminal !!!")
#
#
# button_quit = tkinter.Button(mainapp, text="Quit", command=hello)
# button_quit.pack()
#
# # CheckBox
# check_box = tkinter.Checkbutton(mainapp, text="Publish", offvalue=2, onvalue=5)
#
# check_box.pack()
#
# # RadioBox
#
# radio_box = tkinter.Radiobutton(mainapp, text="Man", value=1)
# radio_box2 = tkinter.Radiobutton(mainapp, text="Woman", value=0)
#
# radio_box.pack()
# radio_box2.pack()
#
# # Scale
#
# scale = tkinter.Scale(mainapp, from_=10, to=100, tickinterval=25)
# scale.pack()
#
# # Spinbox
# spin = tkinter.Spinbox(mainapp, from_=1, to=100)
# spin.pack()
#
# # Listbox
# listbox = tkinter.Listbox(mainapp)
# listbox.insert(1, "Windows")
# listbox.insert(2, "GNU/Linux")
# listbox.insert(3, "MacOS")
# listbox.insert(4, "Android")
# listbox.pack()
#
# # Modal windows / alert_box
#
# """
# showerror
# showinfo
# showwarning
# askquestion
#
# """
# from tkinter import messagebox
#
#
# def show_modal_window():
#     messagebox.showerror("ERROR", "A problem occur !!")
#
#
# button_error = tkinter.Button(mainapp, text="Launch an error", command=show_modal_window)
# button_error.pack()
#
#
# def show_quit_window():
#     messagebox.askquestion("Warning", "Are you sure to quit the program ?")
#
#
# button_question = tkinter.Button(mainapp, text="Exit", command=show_quit_window)
# button_question.pack()
#
#
# def show_confirm_window():
#     messagebox.askokcancel("Warning", "Are you sure to delete the file?")
#
#
# button_confirm = tkinter.Button(mainapp, text="Confirm", command=show_confirm_window)
# button_confirm.pack()
#
#
# def show_retry_window():
#     messagebox.askretrycancel("Warning", "Do you want to retry the execution ?")
#
#
# button_retry = tkinter.Button(mainapp, text="RETRY", command=show_retry_window)
# button_retry.pack()

# Variables control

# Observatory

# def update_label(*args):
#     var_label.set(var_entry.get())
#
#
# var_entry = tkinter.StringVar()
# var_entry.trace_variable("w", update_label)
# entry = tkinter.Entry(mainapp, textvariable=var_entry)
# var_label = tkinter.StringVar()
# label = tkinter.Label(mainapp, textvariable=var_label)
#
# var_label.set("Yo ;)")
#
#
# # print("Label :", var_label.get())
#
# def check_radio(*args):
#     if var_gender.get():
#         var_label_gender.set("Welcome Sir :)")
#     else:
#         var_label_gender.set("Welcome Lady :)")
#
#
# var_gender = tkinter.IntVar()
# var_gender.trace_variable("w", check_radio)
# radio_box = tkinter.Radiobutton(mainapp, text="Man", value=1, variable=var_gender)
# radio_box2 = tkinter.Radiobutton(mainapp, text="Woman", value=0, variable=var_gender)
#
# radio_box.pack()
# radio_box2.pack()
# var_label_gender = tkinter.StringVar()
# label_gender = tkinter.Label(mainapp, textvariable=var_label_gender)
#
# entry.pack()
# label.pack()
# label_gender.pack()

# Menu
# def show_about():
#     about_window = tkinter.Toplevel(mainapp)
#     about_window.geometry("400x120+800+400")
#     about_window.title("About")
#     lb = tkinter.Label(about_window, text="This is my first application in Python :)\n Welcome to the Matrix!")
#     lb.pack()
#
#
# main_menu = tkinter.Menu(mainapp)
#
# first_menu = tkinter.Menu(main_menu, tearoff=0)
# first_menu.add_command(label="Option1")
# first_menu.add_command(label="Option2")
# first_menu.add_command(label="Option3")
# first_menu.add_command(label="Option4")
# first_menu.add_separator()
# first_menu.add_command(label="Quit", command=mainapp.quit)
#
# second_menu = tkinter.Menu(main_menu, tearoff=0)
# second_menu.add_command(label="Command1")
# second_menu.add_command(label="Command2")
# second_menu.add_command(label="Command3")
# second_menu.add_separator()
# second_menu.add_command(label="About", command=show_about)
#
# # Print menu in dropdown list
# main_menu.add_cascade(label="first", menu=first_menu)
# main_menu.add_cascade(label="second", menu=second_menu)
#
# # Main loop
# mainapp.configure(menu=main_menu)
#
# mainapp.mainloop()

# Time management

#import time

# print("First text")
#
# time.sleep(5)
#
# print("Second text")

# Departure time : January, 1st  1970 at 00:00

# Timestamp

# print(time.time())
#
# begin = time.time()
# print("Beginning")
#
# time.sleep(5)
# end = time.time()
# print("end")
#
# print(f"Time elapsed : {end - begin} s") # rather than a format
#
# print(time.localtime())
#
# """
#
#                         localtime()
#     (TIMESTAMP) ------------------------------> Structure of time
#                <------------------------------
#                           mktime()
#
# """
#
# tps = time.localtime()
# print(tps)
#
# tps = time.mktime(tps)
# print(tps)


# print(time.strftime("%A-%Y-%d-%m ///%Z"))

# Date management

# import datetime
#
# from datetime import date
#
# date1 = datetime.datetime(2022, 3, 30, 00, 24, 25)
# date2 = datetime.datetime(2022, 1, 30, 00, 24, 25)
#
# date1 = datetime.date(2022, 3, 30)
# date2 = datetime.date(2022, 4, 30)
#
# print(date1.year)
# print(type(date1))
#
# # print(date1)
#
# if date1 < date2:
#     print("date2 is more recent than date1")
# else:
#     print("date1 is more recent than date2")
#
# t1 = datetime.time(00, 51, 42)
# print(t1)
#
# now = date.today()
# born = datetime.date(1992, 10, 9)
# print(f"{now.year - born.year} years old.")
# print(now)

"""

Asynchronous programming

"""

# import time
# import threading

# Locks

# my_lock = threading.RLock()
#
#
# class MyProcess(threading.Thread):
#     def __init__(self):
#         threading.Thread.__init__(self)

    # def run(self) -> None:
    #     i = 0
    #     while i < 3:
    #         print(threading.currentThread())
    #         time.sleep(0.3)
    #         i += 1

    # def run(self):
    #     i = 0
    #     while i < 3:
    #         with my_lock:
    #             letters = "ABC"
    #             for lt in letters:
    #                 print(lt)
    #                 time.sleep(0.3)
    #         i += 1


# def process_one():
#     i = 0
#     while i < 3:
#         print("0000000")
#         time.sleep(0.1)
#         i += 1
#
#
# def process_two():
#     i = 0
#     while i < 3:
#         print("xxxxxxxxx")
#         time.sleep(0.1)
#         i += 1


# process_one()
# process_two()

# parallel programming

# thread1 = threading.Thread(target=process_one())
# thread2 = threading.Thread(target=process_two())

# thread1 = MyProcess()
# thread2 = MyProcess()
#
# thread2.start()
# thread1.start()
#
# thread1.join()  # join is a blocking process
# thread2.join()
#
# print("End of Program")

"""

HTTP server and web page

"""

"""Date : 02/04/2022
       Project name : Matrix
       Creator : TUO Cherif
       Aim : Learn the basis of Python.

       processing"""

""" Database with sqlite"""

import sqlite3

connection = sqlite3.connect("base") # variable of connection

# CRUD : Create, Read, Update, Delete
cursor = connection.cursor()

my_username = "Cherif,"  # tuple

cursor.execute('SELECT * FROM ln_users WHERE user_name= ?', my_username)
# ? to secure sql and replace it by the content of my_username

print(cursor.fetchone())

connection.close()


