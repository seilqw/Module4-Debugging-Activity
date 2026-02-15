# Author: Seil Tekinaeva
# Date: Feb 11
# Problem 1

def problem1():
# A time traveler has suddenly appeared in your classroom!

# Create a variable representing the traveler's
# year of origin (e.g., year = 2000)
# and greet our strange visitor with a different message
# if he is from the distant past (before 1900),
# the present era (1900-2020) or from the far future (beyond 2020).

    year = int(input("Greetings! What is your year of origin? "))
# Mistake: single equal for assignment, parentheses, missed quotation

    if year <= 1900:
        print ("Woah, that's the past!")
    elif year > 1900 and year < 2020:
        print ("That's totally the present!")
    else:
        print ("Far out, that's the future!!")

# Mistake: "and" insted of "&&", else is the last condition not elif
problem1()

# Problem 2
def problem2():
# Create a collection of these authors and the year they kicked the bucket
# print the collection in the following format:

# Charles Dickens died in 1870.

# Charles Dickens, 1870
# William Thackeray, 1863
# Anthony Trollope, 1882
# Gerard Manley Hopkins, 1889

    authors = {
        "Charles Dickens": "1870",
        "William Thackeray": "1863",
        "Anthony Trollope": "1882",
        "Gerard Manley Hopkins": "1889"
    }
# changed variable name to "author", added indentation and }

    for author, date in authors.items():
        print(author + " died in " + date + ".")
# changed for loop syntax
# changed old version syntax for new
# fixed variable name,capitalization, indentation
problem2()

# Problem 3
def problem3():
# Write a program that will average 3 numeric exam grades, return an average
# test score, a corresponding letter grade, and a passing message 

# Average Grade
# 90+	A
# 80-89	B
# 70-79	C
# 60-69	D
# 0-59	F

# Exams: 89, 90, 90
# Average: 90
# Grade: A
# Student is passing.

# Exams: 50, 51, 0
# Average: 33
# Grade: F
# Student is failing.

    exam_one = int(input("Input exam grade one: "))

    exam_two = int(input("Input exam grade two: "))

    exam_three = int(input("Input exam grade three: "))
# fixed: double )), consistent variable name type
    grades = [exam_one, exam_two, exam_three]
# added:,
    total = 0
    for grade in grades:
          total+= grade

    avg = total / len(grades)
    avg = round(avg, 2)

    if avg >= 90:
        letter_grade = "A"
    elif avg >= 80:
        letter_grade = "B"
    elif avg > 69 and avg < 80:
        letter_grade = "C"
    elif avg <= 65 and avg >= 69:
        letter_grade = "D"
    else:
        letter_grade = "F"
# simplified ranges
# fixed missed columns
# changed sum variable, because its function
# fixed indentations

    for grade in grades:
        print("Exams: ", grade)

    print("Average: ", avg)

    print("Grade: ", letter_grade)
# fixed wrong syntax
# missed para

    if letter_grade == "F":
        print ("Student is failing.")
    else:
        print ("Student is passing.")
problem3()

#Problem 4
def problem4():

    greeting = input("Hello, possible pirate! What's the password?")
    if greeting == ["Arrr!"]:
        print("Go away, pirate.")
    else:
        print("Greetings, hater of pirates!")
# Replaced ) to ]
# Replaced elif to else
problem4()

#Problem 5
def problem5():

    currentTimeStr = input("What is the current time (in hours 0-23)? ")
    waitTimeStr = input("How many hours do you want to wait? ")

    currentTimeInt = int(currentTimeStr)
    waitTimeInt = int(waitTimeStr)

    finalTimeInt = (currentTimeInt + waitTimeInt) % 24

    print(finalTimeInt)
# fixed inconsistent variable names
# added missing ",?
# added % for the remainder
problem5()

#Problem 6
def problem6():
    str_current_time = input("What time is it now?")
    str_wait_time = input("What is the number of hours to wait?")
    current_time = int(str_current_time)
    wait_time = int(str_wait_time)

    time_when_alarm_go_off = (current_time + wait_time) % 24
    print(time_when_alarm_go_off)
# fixed variable that is a function
# added %24 because 24hrs a day
problem6()
