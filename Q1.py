
# Q1 Switch values of two integers
# Write a Python program that stores two integer values in variables n1 and n2, swaps their values, and
# prints both variables before and after swapping

# n1 = 20
# n2 = 30
# n3=n1
# n1=n2
# n2=n3
# print("Updated N1=",n1,"\n","N2=",n2);

# ..........................................................................................................

# Q2 .Switch values of two strings (characters)
# Write a Python program that stores two words in variables char1 and char2, 
# swaps the text between them,
# and prints both variables after swapping

# char1 = "hello"
# char2 = "java"
# char3=char1;
# char1=char2;
# char2=char3;

# print("Update value=","char1=",char1,"\n","char2=",char2);


# --------------------------------------------------------------------
# Q3 Switch one string value with one integer value
# Python variables can hold any data type. Write a program that stores an integer in n1 and a string in
# char2, swaps them, and prints the new values along with their data types using type()

# n1 = 200
# char2 = "java"
# char3=char2;
# char2=n1;
# n1=char3;
# print("n1=",n1,"char2=",char2);
# print(type(n1),type(char2));


# ------------------------------------------------------------

# Q4 Switch values of two floats
# Write a Python program that stores two decimal numbers in f1 and f2, swaps their values, and prints the
# result.
# INPUT


# f1 = 12.5
# f2 = 7.25
# f3=f1;
# f1=f2;
# f2=f3;
# print("f1=",f1,"f2=",f2);

# --------------------------------------------------------------------------------------------------

# Q5.Switch values of two booleans
# Write a Python program that stores True in flag1 and False in flag2, 
# swaps them, and prints both flags
# after swapping.
# INPUT

# flag1 = True
# flag2 = False

# flag3=flag1;
# flag1=flag2;
# flag2=flag3;

# print("flag1=",flag1,"flag2=",flag2);


# --------------------------------------------------------------------------------

#Q6.Switch two integers without using a third variable
# Write a Python program that swaps the values of n1 and n2 without creating any extra (temporary)
# variable. Try solving it using arithmetic operators (+ and -).

# n1 = 45
# n2 = 90

# n1=n1+n2
# n2=n1-n2;
# n1=n1-n2;

# print("n1=",n1,"n2=",n2);


# Q7.Rotate values of three variables
# Write a Python program that rotates the values of three variables a, b and c to the left, so that a gets b's
# value, b gets c's value, and c gets a's original value.
# INPUT
# a = 1
# b = 2
# c = 3
 
# a,b,c=b,c,a;

# print("a=",a,"b=",b,"c=",c);

#Q8.A customer deposits money into their bank account. Write a Python program that adds the deposit
# amount to the current balance and prints the balance before and after the deposit.
# INPUT
# current_balance = 10000
# deposit_balance = 5000
# OUTPUT
# Before deposit: current_balance = 10000
# After deposit: current_balance = 15000



# current_balance = 10000

# deposit_balance = 5000

# current_balance+=deposit_balance

# print("current_balance=",current_balance);


#Q9 Update balance after withdrawal
#A customer withdraws cash from an ATM. Write a Python program that subtracts the withdrawal amount
#from the account balance and prints the balance before and after the withdrawal.

# balance = 12000
# withdrawal = 7000

# balance-=withdrawal

# print("balance=",balance);

#10.Increase shopping cart items by 3
# A shopper adds 3 more items to their online shopping cart. Write a Python program that increases the cart
# count by 3 and prints the updated number of items.
# INPUT
# cart_items = 5
# OUTPUT
# After: cart_items = ?

# cart_items=5;
# addItems1=1;
# addItems2=1;
# addItems3=1;

# cart_items+=addItems1+addItems2+addItems3;
# print("cart_items=",cart_items);

#11.Apply a 20% discount to a price
# A store is running a 20% off sale. Write a Python program that calculates the discount amount, subtracts it
# from the original price, and prints the final price.
# INPUT


# price = 1000

# final_price=(price*20)/100;

# print("Final_price_",final_price);

#Q12.Transfer money between two accounts
# Account A sends money to Account B. Write a Python program that deducts the transfer amount from
# account_a, adds it to account_b, and prints both balances after the transfer.
# INPUT


# account_a = 8000;
# account_b = 2000;
# transfer = 1500;

# account_a=account_a-transfer;
# account_b+=transfer;

# print("AC_a=",account_a,"AC_b=",account_b);



#13.Decrease stock after a sale
# A shop sells some units of a product. Write a Python program that reduces the available stock by the
# number of items sold and prints the remaining stock.
# INPUT
# stock = 50
# items_sold = 12
# stock=stock-items_sold;
# print("current_Stock",stock)


# Q14 Calculate cart total
# Write a Python program that calculates the total cost of a shopping cart by multiplying the number of
# items by the price of each item, then prints the total.
# INPUT
# cart_items = 4;
# price_per_item = 250;
# final_bill=cart_items * price_per_item;

# print("final_Bill=",final_bill);


# Q15 Add 18% GST to a bill
# GST (Goods and Services Tax) of 18% is added to a restaurant bill. Write a Python program that calculates
# the GST amount and prints the final payable bill.
# INPUT


# bill_amount = 2000
# gst_Percent=18

# final_bill=((bill_amount*18)/100)+(bill_amount);

# print("Final_bill_",final_bill);


# Q16 Credit 5% cashback on a purchase
# A customer pays for a purchase from their wallet and receives 5% cashback on the purchase amount.
# Write a Python program that deducts the purchase, adds the cashback, and prints the cashback and final
# balance.
# INPUT


# balance = 7000
# purchase = 3000

# purchase_cashBack=((purchase*5)/100);
# balance=(balance-purchase)+(purchase_cashBack);

# print("Current_balance_=",balance)

# Q17 Calculate student percentage
# Write a Python program that calculates a student's percentage from the marks obtained and the
# maximum marks, using the formula (obtained / total) x 100, and prints the result.
# INPUT



# obtain_marks = 430
# out_of = 500

# percentage_of_student_Marks=(obtain_marks/out_of)*100;

# print("percentage_of_student_Marks=",percentage_of_student_Marks,"%");
# --------------------------------------------------------------------

# Q18 Calculate total and average of 4 subjects
# A student has marks in 4 subjects. Write a Python program that stores each subject's marks in a separate
# variable, calculates the total marks and the average marks, and prints both.
# INPUT
# Subject1= 80
# Subject2= 75
# Subject3= 90
# Subject4= 85

# total=(Subject1+Subject2+Subject3+Subject4);
# avg=(total/4)
# print("total=",total,"Avg=",avg);

# ---------------------------------------------------------------------
#     Q19 Calculate average of 3 numbers
# Write a Python program that stores three numbers, adds them together, divides the sum by 3, and prints
# the average.
# INPUT
# num1 = 25
# num2 = 35
# num3 = 45

# Average = (num1+num2+num3)/3
# print("Avg=",Average);

# ----------------------------------------------------------------
# Q20 Calculate total and percentage of 5 subjects

# A student has marks in 5 subjects, each out of 100. Write a Python program that calculates the total marks
# and the overall percentage, and prints both.
# INPUT
# marks = 78, 85, 92, 66, 74
# out_of = 500

# Total = 78+85+92+66+74;
# Percentage = (Total/out_of)*100
# print("Percentage=",Percentage,"%","Total=",Total)

# -------------------------------------------------------------------
#22.Convert CGPA to percentage (CGPA x 9.5)
# Many universities convert CGPA (Cumulative Grade Point Average) to percentage by multiplying it by 9.5.
# Write a Python program that converts the given CGPA and prints the percentage.
# INPUT
# cgpa = 8.2
# OUTPUT
# Percentage = 

# Percentage=(8.2*9.5);
# print("Percentage=",Percentage)

# -----------------------------------------------------
# Q23 Calculate marks needed to reach a target
# A student wants to reach a target score. Write a Python program that calculates how many more marks
# the student needs by subtracting current marks from the target, and prints the result.
# INPUT
# current_marks = 310
# target_marks = 400
# OUTPUT
# Marks needed = ?

# current_marks = 310;
# target_marks = 400;
# marks_needed=target_marks-current_marks
# print("markneeded=",marks_needed);

# ------------------------------------

# Q24 Calculate profit or loss percentage
# A shopkeeper buys an item at cost price and sells it at selling price. Write a Python program that
# calculates the profit (or loss) amount and its percentage using (profit / cost_price) x 100.
# INPUT
# cost_price = 500
# selling_price = 600
# OUTPUT
# Profit or Loss = ?

# cost_price = 500
# selling_price = 600

# # profit will be 100;

# profit_percentage=(100/cost_price)*100

# print("profit_percentage",profit_percentage,"%");

# -------------------------------------------

# Q25 Calculate simple interest
# Write a Python program that calculates Simple Interest using the formula SI = (P x R x T) / 100, where P is
# principal, R is rate per year, and T is time in years.
# INPUT
# principal = 10000
# rate = 5
# time = 2
# OUTPUT
# Simple Interest = ?

# principal = 10000
# rate = 5
# time = 2
# si=(principal*2*5)/100;
# print("Simple_Intrest=",si);


# ------------------------------------------------

#Q26.Write a Python program that calculates Compound Interest. First find the amount using A = P x (1 + R/100)
# ** T, then calculate CI = A - P, and print the result.
# INPUT
# principal = 10000
# rate = 5
# time = 2
# OUTPUT
# Compound Interest = ?

# principal = 10000
# rate = 5
# time = 2
# Amt=principal*(1+rate/100)**2

# CI=Amt-principal

# print("CompoundIntrest",CI);
# ----------------------------------------------------------------------------------------
#Q27.Calculate tax on income
# Write a Python program that calculates the tax payable on a person's yearly income at the given tax rate
# (in %), and prints the tax amount.
# INPUT
# income = 500000
# tax_rate = 10

# tax=(500000*10)/100
# print("tax=",tax);

# ----------------------------------------------------------------------------

# Q28 Calculate percentage increase or decrease
# Write a Python program that calculates the percentage change between an initial value and a final value
# using ((final - initial) / initial) x 100, and prints whether it is an increase or decrease.
# INPUT
# initial_value = 200;
# final_value = 250;
# OUTPUT
# DecreasPercentage_Change = ((final_value - initial_value) / initial_value) * 100
# print("DecreasPercentage_Change=",DecreasPercentage_Change)
 

#29. Calculate total amount after simple interest
# Write a Python program that calculates the Simple Interest on a loan and then adds it to the principal to
# find the total amount to be repaid.
# INPUT
# principal = 20000
# rate = 8
# time = 3
# # OUTPUT
# Total_Amount = 0

# Si=(principal * rate * time)/100;
# print("Si=",Si);

# Total_Amount = principal+Si
# print("Total=",Total_Amount);

# ------------------------------------------------------


# Q30 Calculate discount percentage
# A product's marked price is reduced during a sale. Write a Python program that calculates the discount
# amount and the discount percentage using (discount / marked_price) x 100.
# INPUT
marked_price = 1500
selling_price = 1200
# OUTPUT
Discount_Percent = 0;
discount=marked_price-selling_price;

Discount_Percent=(discount / marked_price) * 100;

print("Discount_Percent",Discount_Percent,"%");



# ----------------------------------------------------------
# Calculate net salary after PF deduction
# An employee's PF (Provident Fund) is deducted from their gross salary. Write a Python program that
# calculates the PF amount at the given rate and prints the net (in-hand) salary.
# INPUT
# gross_salary = 60000
# pf_rate = 12
# # OUTPUT
# PF = 0
# Net_Salary = 0


# pf=gross_salary*pf_rate/100
# print("pf",pf);
# Net_Salary=gross_salary-pf;
# print("Net_salary_",Net_Salary);


# -----------------------------------------------------

# -Q32 Calculate selling price for a target profit
# A trader wants to earn a fixed profit percentage on an item. Write a Python program that calculates the
# selling price using cost_price + (cost_price x profit_percent / 100).
# INPUT
# cost_price = 800
# profit_percent = 25
# OUTPUT
# Selling Price = 

# cost_price = 800;
# profit_percent = 25;
# profit=cost_price*profit_percent/100

# print("profit",profit)

# selling_price=cost_price+profit
# print("selling_price=",selling_price);


# Q34 Convert float to string
# Write a Python program that converts a float value to a string using str() and prints the result along with
# its data type.
# INPUT
# 45.67
# OUTPUT
# f=45.67
# str1=str(f)
# print(type(str1),"=",str1);




# Q35 Convert 20°C to Fahrenheit
# Write a Python program that converts a temperature from Celsius to Fahrenheit using the formula F = (C x
# 9/5) + 32, and prints the result.
# INPUT
# 20°C
# OUTPUT
# f=(20 * 9/5) + 32
# print("f",f)

# Q36.Convert 50°F to Celsius
# Write a Python program that converts a temperature from Fahrenheit to Celsius using the formula C = (F 
# 32) x 5/9, and prints the result.
# INPUT
# 50°F
# OUTPUT
# F=50
# C = (F-32) * 5/9
# print("C",C);

# Q37.Convert integer to binary
# Write a Python program that converts a decimal integer into its binary form using the built-in bin()
# function, and prints the result.
# INPUT
# 25
# OUTPUT

# num1=25
# Binary=bin(num1)
# print("Binary=",Binary)


#38Convert string to integer
# User input in Python always comes as a string. Write a program that converts the string "150" into an
# integer using int(), adds 50 to it, and prints the result.
# INPUT
# "150"
# OUTPUT

# str1="150";

# num1=int(str1)
# print("Before convisation string",type(str1))
# print("convirsion of a string in a int",num1,type(num1));


# Q39 Convert integer to float
# Write a Python program that converts an integer to a float using float() and prints the result along with its
# data type.
# INPUT
# 42
# OUTPUT

# num1=42;
# num2=float(42)
# print("Before convert int =",num1,type(num1))
# print("after conviert int in float =",type(num2),num2);




# Q40 Convert binary to integer
# Write a Python program that converts a binary string back into a decimal integer using int(value, 2), and
# prints the result.
# INPUT
# "11001"

# binary="11001"
# val=int(binary,2)


# print("Val",val,type(val));



# Convert integer to hexadecimal
# Write a Python program that converts a decimal integer into its hexadecimal form using the built-in hex()
# function, and prints the result.
# INPUT
# 255

# val=255;
# hexa=hex(val)
# print("hexa=",hexa,type(hexa));

 
#  Q42 Convert kilometres to miles (1 km = 0.621371 miles)
# Write a Python program that converts a distance in kilometres to miles by multiplying it by 0.621371, and
# prints the result.
# INPUT
# 10 km


# mile_per_km= 0.621371 ;
# km=10;
# mile=km*mile_per_km;
# print("Mile=",mile)


# Q43 Convert minutes to hours and minutes
# Write a Python program that converts a total number of minutes into hours and remaining minutes using
# the // (floor division) and % (modulus) operators.
# INPUT
# 135 minutes
# OUTPUT
# ? hours ? minutes

# min_in_hr=60;
# total_min=135;
# min=total_min % min_in_hr ;
# hr=total_min // min_in_hr

# print("hr",":""min","\n",hr,":",min);


# Q44 Calculate area of a triangle
# 9 questions
# Write a Python program that calculates the area of a triangle using the formula Area = 1/2 x base x height,
# and prints the result.
# INPUT
# base = 10
# height = 6
  
# base=10;
# height=6;
# Area=1/2*base*height;
# print("Area",Area);

# Q45 Calculate perimeter of a square
# Write a Python program that calculates the perimeter of a square using the formula Perimeter = 4 x side,
# and prints the result.
# INPUT
# side = 9
# OUTPUT
# Perimeter = 

# side=9
# Perimeter = side*4;
# print("perameter=",Perimeter);


# Q46.Calculate diameter of a circle
# Write a Python program that calculates the diameter of a circle using the formula Diameter = 2 x radius,
# and prints the result.
# INPUT
# radius = 14
# radius=14;
# diameter=2*radius;
# print("diameter",diameter);


# Q47.Calculate volume of a cube
# Write a Python program that calculates the volume of a cube using the formula Volume = side ** 3, and
# prints the result.
# INPUT
# side = 5
# OUTPUT
# Volume = ?

# side=5;
# volume=side**3 
# print("volume of the cube =",volume);



# Q48 Calculate surface area of a cuboid
# Write a Python program that calculates the total surface area of a cuboid using the formula 2 x (lb + bh +
# hl), and prints the result.
# INPUT
# l = 4
# b = 3
# h = 2
# OUTPUT
# Surface Area = 

# l=4;
# b=3;
# h=2;

# Surface =2 * (l*b + b*h +h*l)
# print("surface",Surface);



# Q49 Calculate area of a rectangle
# Write a Python program that calculates the area of a rectangle using the formula Area = length x breadth,
# and prints the result.
# INPUT
# length = 12
# breadth = 8
# OUTPUT
# Area = 

# length=12;
# width=8;
# Area=length*width
# print("Area",Area);



# Q.50Calculate area and circumference of a circle
# Write a Python program that calculates the area (pi x r²) and circumference (2 x pi x r) of a circle. Use pi =
# 3.14 or math.pi, and print both values.
# INPUT
# radius = 7
# OUTPUT
# Area = ?
# Circumference = ?

# radius=7;
# pi=22/7;

# Area=(pi*radius**2)
# print("Area=",Area);

# circumference=(2*pi*radius)
# print("circumference",circumference);



# Q51 Calculate volume of a cylinder
# Write a Python program that calculates the volume of a cylinder using the formula Volume = pi x r² x h, and
# prints the result.
# INPUT
# radius = 3
# height = 10
# OUTPUT
# Volume = ?



# r=3;
# h=10;
# pi=22/7;


# Volume = pi * r**2 * h
# print("volume=",Volume);



# Q52 Calculate hypotenuse of a right triangle
# Write a Python program that calculates the hypotenuse of a right-angled triangle using Pythagoras'
# theorem, c = (a² + b²) ** 0.5, and prints the result.
# INPUT
# a = 3
# b = 4

# a=3;
# b=4;
# Hypotenuse=(a**2 + b**2) ** 0.5

# print("Hypotenuse",Hypotenuse);

# Q53 Square of sum: (x + y)²
# 11 questions
# Write a Python program that evaluates (x + y)² for the given values. Verify your answer by also calculating
# x² + 2xy + y² and checking that both results match.
# INPUT
# x = 5
# y = 7

# x = 5;
# y = 7;

# res=x**2 + 2*x*y + y**2
# print("Squareof the sum =",res);


# Q54 Simplify expression: x² - 4x + 4
# Write a Python program that evaluates the expression x² - 4x + 4 for the given value of x, and prints the
# result.
# INPUT
# x = 3

# x=3;

# res=x**2 - 4*x + 4

# print("res=",res)


# Q55 Evaluate: (a + b)(a - b)
# Write a Python program that evaluates (a + b)(a - b) for the given values. Verify your answer by also
# calculating a² - b² and checking that both results match.
# INPUT
# a = 6
# b = 2

# a = 6
# b = 2

# res=(a+b)*(a-b)
# print("res=",res);

# varify=a**2 - b**2


# print("varify=",varify)

# print(varify==res);



# Q56 Sum of cubes: a³ + b³
# Write a Python program that evaluates a³ + b³ for the given values using the ** operator, and prints the
# result.
# INPUT
# a = 1
# b = 2

# res=a**3 + b**3;

# print("sum of cube =",res)



# Q57 Simplify: (x - y)²
# Write a Python program that evaluates (x - y)² for the given values. Verify your answer by also calculating
# x² - 2xy + y² and checking that both results match.
# INPUT

# x = 10
# y = 6


# res=(x-y)**2
# print("res of the (x-y)**2=",res);

# res2=x**2 - 2*x*y + y**2
# print("res of the x**2-y**2+2xy=",res2)

# print("varify the both=",res,"=",res2,res==res2)


# Q58 Difference of cubes: x³ - y³
# Write a Python program that evaluates x³ - y³ for the given values using the ** operator, and prints the
# result.
# INPUT
# x = 4
# y = 1

# differ=x**3-y**3

# print("different of x y cube =",x**3,"-",y**3,"=", differ)


# Q59 Cube of sum: (a + b)³
# Write a Python program that evaluates (a + b)³ for the given values. Verify your answer by also calculating
# a³ + 3a²b + 3ab² + b³.
# INPUT
# a = 2
# b = 3

# cube_1=(a + b)**3

# cube_2= a**3 + 3*a**2*b + 3*a*b**2 + b**3

# print("cube_1=",cube_1,"cube_2=",cube_2);
# print("varfy the cube_1= cube_2",cube_1,"=",cube_2);


# Q60 Cube of difference: (a - b)³
# Write a Python program that evaluates (a - b)³ for the given values. Verify your answer by also calculating
# a³ - 3a²b + 3ab² - b³.
# INPUT
# a = 5
# b = 2

# cube_1=(a - b)**3

# cube_2= a**3 - 3*a**2*b + 3*a*b**2 - b**3

# print("cube_1=",cube_1,"cube_2=",cube_2);
# print("varfy the cube_1= cube_2",cube_1,"=",cube_2);


# Q61.Sum of squares: a² + b²
# Write a Python program that evaluates a² + b² for the given values using the ** operator, and prints the
# result.
# INPUT
# a = 3
# b = 4

# res=a**2 + b**2;

# print("res of a² + b²=",res);


# Q62 Square of three terms: (x + y + z)²
# Write a Python program that evaluates (x + y + z)² for the given values. Verify your answer by also
# calculating x² + y² + z² + 2xy + 2yz + 2zx.
# INPUT
# x = 1
# y = 2
# z = 3
# # OUTPUT

# val1=x**2 + y**2 + z**2 + 2*x*y + 2*y*z + 2*z*x
# val2=(x + y + z)**2

# print("val1=",val1,"Val2=",val2)


# Q63 Evaluate: x² + 5x + 6
# Write a Python program that evaluates the expression x² + 5x + 6 for the given value of x, and prints the
# result.
# INPUT
x = 2
# OUTPUT

# res=x**2 + 5*x + 6

# print("res=",res);


# Q64 If user input is:
# 8 questions
# Write a Python program that takes the user's Name, Age, City and Hobby using input(), then prints a short
# personalised story using f-strings, exactly in the format shown.
# Name
# Age
# City
# Hobby
# : Dev
# : 25
# : Jaipur
# : Cooking
# THEN OUTPUT IS :
# Meet Dev, a 25-year-old enthusiast from Jaipur.
# When not busy with daily tasks, Dev loves spending time cooking.
# Life in Jaipur keeps Dev energetic and curious every single day.
# With coding as a passion, the future looks creative and inspiring for Dev in the Jaipur City.


# Name=input("enter the name :");
# Age=int(input("enter the age :"))
# City=input("enter the city :")
# Hobby=input("enter the hoby :");


# print(f"""Meet {Name}, a {Age} -year-old enthusiast from {City}.
# When not busy with daily tasks, {Name} loves spending time {Hobby}.
# Life in {City} keeps {Name} energetic and curious every single day.
# With coding as a passion, the future looks creative and inspiring for {Name} in the {City} City""")
 


#  Q65 Create a Python program that asks the user for the following:
# Write a Python program that collects a person's professional details using input() and prints them as a
# neatly aligned profile card, exactly in the format shown.
# Full Name
# Profession
# OUTPUT FORMAT:
# Name
# Favorite Quote
# : <Full Name>
# Profession
# Experience
# : <Profession>
# Years of Experience
# : <Years of Experience> years
# Quote
# : "<Favorite Quote>"


# Name=input("Enter the name here :");
# Profession=input("What is your profession : ");
# Experience=input("what is your experience :");
# Quote=input("Write your favorite quote :");

# print(f"""
# -------------------------------------------------
# Name                  : <{Name}>
# Profession Experience : <{Profession}>
# Years of Experience   : <{Experience}> years
# Quote                 : <{Quote}>
# ------------------------------------------------- 
#  """)





# Q66 Ask the user:
# Write a Python program for a cinema counter that takes booking details using input() and prints a movie
# ticket, exactly in the format shown.
 


# Movie=input("Enter the name of movie here :");
# Name=input("What is your name : ");
# Seat_No=int(input("what is your seat no :"));
# Time=int(input("Write your movie time :"));


# print(f"""
# -------------------------------------------------
# Movie                 : <{Movie}>
# Name                  : <{Name}>
# Seat_No               : <{Seat_No}>
# Time                  : <{Time}>
# ------------------------------------------------- 
#  """)
 






# Q67 If user input is:
# Seat Number
# Show Time
# Write a Python program that takes the user's Name, Pet Name, Pet Type and Favorite Food using input(),
# then prints a short personalised story using f-strings, exactly in the format shown.


# Name=input("Enter the name here :");
# PetName=input("What is your pet Name: ");
# PetType=input("what is your Pet Type :");
# FavoriteFood=input("Enter your favorite food :");




# print(f"""   
# ---------------------------------------------------------------------------------------
# Say hello to {Name}, who shares a home with a lovely {PetType} named {PetName}.
# Every evening, {Name} and {PetName} go out for a long walk together.
# After the walk, {Name} enjoys a big plate of pasta while {PetName} waits for a treat.
# For {Name}, a happy day always ends with {PetType} and pasta.
# ---------------------------------------------------------------------------------------
#  """);




# Q.68 Create a Python program that asks the user for the following:
# Write a Python program for a college office that takes student details using input() and prints a student ID
# card, exactly in the format shown.


# Name=input("Enter the name here :");
# Roll_No=int(input("what is your Roll no :"));
# Course=input("What is your Course name : ");
# Batch=int(input("Write your Batch :"));


# print(f"""
# -------------------------------------------------
# Name                 : <{Name}>
# Roll_No              : <{Roll_No}>
# Course               : <{Course}>
# Batch                : <{Batch}>
# ------------------------------------------------- 
#  """)
 




# Q69 Ask the user:
# Write a Python program for a restaurant that takes order details using input(), calculates the total
# (Quantity x Price), and prints the bill exactly in the format shown. Convert Quantity and Price to numbers
# before multiplying


# cutomer=input("Enter the cutomer name here :");
# Dish=input("what is your Dish :");
# Quantity=int(input("What is your Quantity : "));
# Price=float(input("What is your price :"));
 
# print(f"""
# -------------------------------------------------
# Customer           : <{cutomer}>
# Dish               : <{Dish}>
# Quantity           : <{Quantity}>
# Price              : <{Price}>
# Total              : <{Quantity*Price}>
# ------------------------------------------------- 
#  """)








# Q70 Ask the user:
# Write a Python program that takes event details using input() and prints a formal invitation card, exactly
# in the format shown.
# Guest Name
# Event Name
# OUTPUT FORMAT:
# 💌
        
    

# Guest=input("Enter the Guest name here :");
# Event=input("what is your Event :");
# Date=int(input("Enter date  : "));
# Venue=input("Enter a venue  :");
 

# print(f""" 


# Guest    : <{Guest} >  
# Event    : <{Event}>
# Date     : <{Date}>
# Venue    : <{Venue}>


# """)





# Q71 Ask the user:
# Date
# Venue
# Write a Python program for a bus booking counter that takes journey details using input() and prints a bus
# ticket, exactly in the format shown.

# Passenger=input("Enter the Passenger name here :");
# route=input("what is your Route :");
# Bus_no=int(input("Enter bus no  : "));
# Departs=input("Enter departs  :");
 

# print(f""" 

# -----------------------------
# Guest    : <{Passenger} >  
# Event    : <{route}>
# Date     : <{Bus_no}>
# Venue    : <{Departs}>
# ------------------------------
# """)
