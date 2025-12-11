# **Personal Information Manager**

This project is a simple Python-based program that collects personal details from the user, performs basic validation, and displays the information neatly. It also demonstrates the use of functions, input handling, loops, lists, and formatted output.

---

## **📌 Project Overview**

The **Personal Information Manager** helps users enter basic personal details such as:

* Favourite food
* Favourite color

It also displays predefined personal data (like name, age, hobbies) and calculates age in months. The goal is to practice Python basics such as:

* Variables
* Functions
* Loops
* Dictionaries
* User input validation

---

## **📁 Folder Structure (as required for submission)**

```
week1-personal-info/
│── personal_info.py
│── README.md
│── test_inputs.txt
└── .gitignore
```



## **🧠 Features of the Program**

* Displays a welcome message
* Collects user input with validation (no empty input allowed)
* Calculates age in months
* Stores predefined information in a dictionary
* Prints all information in a clean format
* Shows a closing thank-you message



## **💻 Code Used (personal_info.py)**

```python
# Welcome Message
print("--"*30)
print("Welcome to the Personal Information Manager!")
print("--"*30)
print()

def get_personal_info():
    return {
        "name": "Ujjwal Kumar",
        "age": 22,
        "city": "Patna",
        "hobbies": ["reading", "coding", "traveling"]
    }

# Get user input
print("Please tell me about yourself:")
print("--"*30)

favourite_food = input("Enter your favourite food: ")
while favourite_food == "":
    print("Favourite food cannot be empty. Please enter again.")
    favourite_food = input("Enter your favourite food: ")

favourite_color = input("Enter your favourite color: ")
while favourite_color == "":
    print("Favourite color cannot be empty. Please enter again.")
    favourite_color = input("Enter your favourite color: ")

# Calculate age in months
age_in_months = 22 * 12

# Display the information
personal_info = get_personal_info()
print("--"*30)
print("Personal Information:")
print("--"*30)

print(f"Name: {personal_info['name']}")
print(f"Age: {personal_info['age']} years ({age_in_months} months)")
print(f"City: {personal_info['city']}")
print(f"Hobbies: {', '.join(personal_info['hobbies'])}")
print(f"Favourite Food: {favourite_food}")
print(f"Favourite Color: {favourite_color}")

# Bye message
print("--"*30)
print("Thank you for using the Personal Information Manager!")
print("--"*30)
print()





## **Sample Input (test_inputs.txt)**


Chicken
black

## **Expected Output Example**

------------------------------------------------------------
Welcome to the Personal Information Manager!
------------------------------------------------------------

Please tell me about yourself:
------------------------------------------------------------
Enter your favourite food: Chicken
Enter your favourite color: black
------------------------------------------------------------
Personal Information:
------------------------------------------------------------
Name: Ujjwal Kumar
Age: 22 years (264 months)
City: Patna
Hobbies: reading, coding, traveling
Favourite Food: pizza
Favourite Color: blue
------------------------------------------------------------
Thank you for using the Personal Information Manager!
------------------------------------------------------------
```

---

## **🗂️ .gitignore**

__pycache__/
*.pyc
*.log
```

---

## **📌 How to Run**

1. Open terminal inside project folder
2. Run the script:

```
python personal_info.py
```

You will be asked to enter your favourite food & colour.

---

