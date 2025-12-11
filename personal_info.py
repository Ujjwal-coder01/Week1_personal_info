# Ujjwal Kumar
# Personal information Manager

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
#Get your user input
print("please tell me about yourself:")
print("--"*30)
   
favourite_food= input("Enter your favourite food: ")
while favourite_food=="" :
        print("Favourite food cannot be empty. Please enter again.")
        favourite_food = input("Enter your favourite food: ")
    
favourite_color= input("Enter your favourite color: ")
while favourite_color=="" :
        print("Favourite color cannot be empty. Please enter again.")
        favourite_color = input("Enter your favourite color: ")
    

#calculate age in months

age_in_months= 22*12

#display the information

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