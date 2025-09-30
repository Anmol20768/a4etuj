def get_age():
    try:
        age_input = input("Enter your age: ")
        age = int(age_input)
        
        if age < 0:
            raise ValueError("Age cannot be negative.")
        
        print(f"Your age is: {age} years.")
    
    except ValueError:
        print("Invalid input! Please enter a valid positive whole number for age.")

get_age()
