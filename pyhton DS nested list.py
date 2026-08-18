"""1. Create a list containing 10 student names. Write a program to add a new student at the end, insert another student at the beginning, and remove one student by name.
Display the final list."""
student=["Ramya","Raghu","Srivally","Pinky","Hardhik","Charvik","Vimmu","Madhu","Haritha","Sagar"]
print(student)
student.append("Srilatha")
student.insert(0,"Raju")
student.remove("Pinky")
print("final list",student)

"""2. Given the list numbers = [12, 5, 8, 21, 5, 30, 8, 15], write a program to find the maximum value,
minimum value, total sum, and average of the numbers without using external libraries."""
numbers=[12,5,8,21,5,30,8,15]
maximum=max(numbers)
print("Maximum",maximum)
minimum=min(numbers)
print("Minimum",minimum)
total =sum(numbers)
print("total",total)
average=total/len(numbers)
print("Average:",average)

"""3. Given numbers = [10, 20, 10, 30, 40, 20, 50], write a program to create a new list containing only
unique values while preserving their original order."""
numbers=[10,20,10,30,40,20,50]
unique_numbers=list(dict.fromkeys(numbers))
print("Unique_numbers:",unique_numbers)

"""4. Given a list of numbers, write a program to separate the even numbers and odd numbers into two
different lists. Display both lists and their counts."""
numbers=[11,12,13,14,15,16,17,18]
even_numbers=[num for num in  numbers if num%2==0]
odd_numbers=[num for num in numbers if num%2!=0]
print("Even numbers:",even_numbers)
print("Even count:",len(even_numbers))
print("Odd numbers:",odd_numbers)
print("Odd count:",len(odd_numbers))

"""5. Given marks = [78, 45, 92, 66, 35, 88, 55], write a program to sort the marks in ascending and
descending order, then display the top three marks."""
marks=[78,45,92,66,35,88,55]
assending=sorted(marks)
decending=sorted(marks,reverse=True)
print("Assending order:",assending)
print("Decending order:",decending)
print("Top three marks:",decending[:3])

"""1. Create two sets: python_students and sql_students. Find and display the students who are learning
both Python and SQL."""
python_students={"Ramya","Raghu","Srivally","Pinky"}
sql_students={"Madhu","Haritha","Ramya","Raghu"}
both=python_students.intersection(sql_students)
print("the sudents who are learning both python and SQL:",both)

"""2. Using two sets of student names, find the students who are learning Python but not SQL. Also find the
students who are learning SQL but not Python."""
python_students={"Pinky","Hardhik","Charvik","Vimmu"}
sql_students={"Hardhik","Charvik","Madhu","Haritha"}
python_only=python_students-sql_students
sql_only=sql_students-python_students
print("learning python but not sql:",python_only)
print("learning SQLbut but not python:",sql_only)


"""3. Create a set from a list containing duplicate values. Write a program to remove the duplicates and then
display the number of unique values."""
numbers=[12,14,16,18,20,22]
unique_numbers=set(numbers)
print("unique values:",unique_numbers)
print("the number of unique values:",len(unique_numbers))

"""4. Given two sets of numbers, demonstrate union, intersection, difference, and symmetric difference.
Display the result of each operation with clear labels."""
s1={1,2,3,4,5,6}
s2={5,6,7,8,9,10}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s1^s2)

"""5. Create a set of employee IDs. Write a program that accepts an employee ID from the user and checks
whether that ID exists in the set. Display an appropriate message such as 'Employee ID found' or
'Employee ID not found'."""
employee_ids={101,102,103,104,105}
emp_id=input("enter employee id:")
if emp_id in employee_ids:
      print("employee ID found")
else:
      print("employee ID not found")

"""1. Create a dictionary containing a student's name, age, course, and marks. Write a program to add a new
key called city, update the marks, and display all key-value pairs."""
student = {"name": "Ramya","age": 22,"course": "Python","marks": 85}
student["city"] = "Hyderabad"
student["marks"] = 95
for key, value in student.items():
   print(key, ":", value)


"""2. Create a dictionary containing employee names as keys and their salaries as values. Write a program to
find and display the employee with the highest salary and the employee with the lowest salary."""
employee={"Virat":18000,"Rohit":45000,"dhoni":70000,"siraj":77000}
highest_employee=max(employee,key=employee.get)
lowest_employee=min(employee,key=employee.get)
print("Highest salary employee:",highest_employee)
print("Highest salary:",employee[highest_employee])
print("lowest salary employee:",lowest_employee)
print("lowest salary:",employee[lowest_employee])

"""3. Given sales = {'Monday': 12000, 'Tuesday': 15000, 'Wednesday': 9000, 'Thursday': 18000, 'Friday':
4000}, find the total sales, average sales, and day with the highest sales."""
sales={'Monday':12000,'Tuesday':15000,'Wednesday': 9000, 'Thursday': 18000, 'Friday':4000}
total_sales=sum(sales.values())
average_sales=total_sales/len(sales)
highest_sales_day=max(sales,key=sales.get)
print("Total_sales:",total_sales)
print("Average_sales:",average_sales)
print("Highest_sales_day:",highest_sales_day)

"""4.Create a dictionary from two lists: names = ['Asha', 'Ravi', 'John'] and marks = [85, 72, 91]. The
names should become keys and the marks should become values. Display the resulting dictionary."""
names=['Asha','Ravi','John']
marks=[85,72,91]
student_marks=dict(zip(names,marks))
print(student_marks)














 
