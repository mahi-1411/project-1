
# 2)
# def atm():
#     balance = 1000

#     while True:
#         print("\n===== ATM MENU =====")
#         print("1. Deposit")
#         print("2. Withdraw")
#         print("3. Check Balance")
#         print("4. Exit")

#         choice = int(input("enter the choice:="))

#         if choice == 1:
#          amount = int(input("enter the amount :="))
#          balance = balance + amount
#          print("deposit succesfully")
#          print("total balance :=",balance)

#         elif choice == 2:
#          amount = int(input("enter the ammount :="))
     
#          if amount <= balance:
#             balance = balance - amount
#             print("balance :=",balance)
#             print("you can withdraw")

#          else:
#             print("you can not withdraw")
 
#         elif choice == 3:
#           print("total balance :=",balance)
       

#         elif choice == 4:
#           print("thank you for using ATM")
#           break

#         else:
#           print("invalid sytax")

# a = atm()


# 3. Calculator

# Concepts:

# Functions
# Exception Handling
# While loop

# Features:

# Addition
# Subtraction
# Multiplication
# Division
# Continue until Exit

# def cal():
#     while True:
#        print("1.adition")
#        print("2.sub")
#        print("3.division")
#        print("4.multiplication")

#        try:
#           choice = int(input("enter the choice :="))
#           a = int(input("enter the a :="))
#           b = int(input("enter the b :="))
#           if choice == 1:
#             print("addition is :=",a + b)
#           if choice == 2:
#             print("sub :=",a - b)
#           if choice == 3:
#             print("division :=",a / b)
#           if choice == 4:
#             print("multiplication",a * b)

#        except:
#             print("can not divided by zero")

#        else:
#           print("it is completed")
#           break
       
# c = cal()

#resturant 

# class resulterror(Exception):
#     pass

# try:
#     name = input("enter the name :=")
#     marks = int(input("enter the marks :="))
    
#     if marks < 0 or  marks > 100:
#          raise resulterror("marks avilable is 0 to 100")
    
# except resulterror as e:
#     print(e)


# except ValueError:
#     print("Please enter marks in numbers only")


# else :
#     print("name",name)
#     print("grade A")


# class restuerror(Exception):
#     pass

# try :
#     print("pasta = 350")
#     print("pizza = 450")
#     print("coffee = 300")
#     print("tea = 100")

#     menu = {
#         "pasta" : 350,
#         "pizza": 450,
#         "coffee": 300,
#         "tea": 100
#     }

#     item = input("enter the iteam :=")
#     quantity = int(input("enter the quantity :="))

#     if item not  in menu:
#         raise restuerror("not avilable in menu")
    
#     if quantity <= 0:
#         raise ValueError("pleaze enter the number greater then 0")
    
#     price = menu[item]
#     total = price * quantity

# except restuerror as e:
#     print(e)

# except ValueError as e:
#     print(e)

# else:
#     print("iteam", item)
#     print("quantity ",quantity)
#     print("price",price)
#     print("total",total)

# finally:
#     print("thank you for visiting")

# # 7. Library Management System

# # Concepts:

# # OOP
# # Dictionary

# # Features:

# # Issue Book
# # Return Book
# # Available Books

# class library():
#     def book1(self):
#      book = {
#         "book1" : "python",
#         "book2" : "java",
#         "book3" : "maths" 
#         } 
   
#      isue_book = {}

#      while True:
#          print(book)
#          name = input("enter the book name : ").lower().strip()
         

#          if name in book.values():
#             print("book are avilable")
#             for key,value in list(book.items()):

#               if value == name:
#                 isue_book[key] = value
#                 book.pop(key)
#                 print("issue book succsefully")


#          else:
#             print("book are not avilable")
            
#             break

#          print("............")

#          print("return book")

#          return_book= input("enter the return book name :=").lower().strip()
#          day = int(input("enter the date :="))
         
#          if day < 15:
#                 print("no pannelty")

#          else:
#                 print("give pannelty in 5%")

#          if return_book in isue_book.values():
#            for key , value in list(isue_book.items()):
#              if value == return_book:
#                book[key] = value
#                isue_book.pop(key)
#                print("book return succesfully")

#          else:
#                 print("this book is not return you are isue is onother book")
#                 # break

#          print("...........")

#         #  print("avilable book")

#          if return_book in book.values():
#             print("avilable in book")

#          else:
#             print("not avilable")
         
#          break

# l = library()
# l.book1()
          

         
# 8. Bank Management System

# Practice:

# Constructor
# Inheritance
# super()
# Exception Handling

# Features:

# Create Account
# Deposit
# Withdraw
# Transfer
# Mini Statement

class bank():
    

    def student_account(self,name,balance,account_number):

      self.name = name
      self.balance = balance
      self.account_number = account_number
   
    def fun1(self):

      print("user name is :=",self.name)
      print("balance is :=",self.balance)
      print("account number is :=",self.account_number)
   
   # Deposit

    def deposit(self,value):
      
      self.value = value
      self.balance = value + self.balance

      print("value is :=",self.value)
      print("account total balance is : =",self.balance)


   # Withdraw
   
    def withdraw(self,w_amount):

      self.amount = w_amount 

      if self.balance  >= w_amount:
         self.balance = self.balance - w_amount
         

         print("you can withdraw")

      else:

         print("you can not withdraw")

      print("withdraw ammount is :=",w_amount)
      print("after withdraw total balance is :=" ,self.balance)
    
   # Transfer

    def transfer(self,reciver,amount):

      if amount <= 0 :

         print("invalid account")

      elif self.balance >= amount:

         self.balance = self.balance - amount
         reciver.balance = reciver.balance + amount
         
         print("Transfer succsefully")
         print("sender balance is :=",self.balance)
         print("reciver ammount is :=",reciver.balance)

      else:

         print("Insufficient balance")

class bank():
    

    def student_account(self,name,balance,account_number):

      self.name = name
      self.balance = balance
      self.account_number = account_number
   
    def fun1(self):

      print("user name is :=",self.name)
      print("balance is :=",self.balance)
      print("account number is :=",self.account_number)
   
   # Deposit

    def deposit(self,value):
      
      self.value = value
      self.balance = value + self.balance

      print("value is :=",self.value)
      print("account total balance is : =",self.balance)


   # Withdraw
   
    def withdraw(self,w_amount):

      self.amount = w_amount 

      if self.balance  >= w_amount:
         self.balance = self.balance - w_amount
         

         print("you can withdraw")

      else:

         print("you can not withdraw")

      print("withdraw ammount is :=",w_amount)
      print("after withdraw total balance is :=" ,self.balance)
    
   # Transfer

    def transfer(self,reciver,amount):

      if amount <= 0 :

         print("invalid account")

      elif self.balance >= amount:

         self.balance = self.balance - amount
         reciver.balance = reciver.balance + amount
         
         print("Transfer succsefully")
         print("sender balance is :=",self.balance)
         print("reciver ammount is :=",reciver.balance)

      else:

         print("Insufficient balance")

class bank():
    

    def student_account(self,name,balance,account_number):

      self.name = name
      self.balance = balance
      self.account_number = account_number
   
    def fun1(self):

      print("user name is :=",self.name)
      print("balance is :=",self.balance)
      print("account number is :=",self.account_number)
   
   # Deposit

    def deposit(self,value):
      
      self.value = value
      self.balance = value + self.balance

      print("value is :=",self.value)
      print("account total balance is : =",self.balance)


   # Withdraw
   
    def withdraw(self,w_amount):

      self.amount = w_amount 

      if self.balance  >= w_amount:
         self.balance = self.balance - w_amount
         

         print("you can withdraw")

      else:

         print("you can not withdraw")

      print("withdraw ammount is :=",w_amount)
      print("after withdraw total balance is :=" ,self.balance)
    
   # Transfer

    def transfer(self,reciver,amount):

      if amount <= 0 :

         print("invalid account")

      elif self.balance >= amount:

         self.balance = self.balance - amount
         reciver.balance = reciver.balance + amount
         
         print("Transfer succsefully")
         print("sender balance is :=",self.balance)
         print("reciver ammount is :=",reciver.balance)

      else:

         print("Insufficient balance")


# Sender account
s = bank()
s.student_account("mahi", 30000, "mahi@123")

# Receiver account
r = bank()
r.student_account("jensi", 10000, "jensi@123")

s.deposit(2000)
s.withdraw(14000)

# Correct transfer
s.transfer(r, 2000)
        

        
      
    
       

 

     

    






