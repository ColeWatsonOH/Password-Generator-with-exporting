import random

#Define the character sets.
LOWERCASE_CHARS = 'abcdefghijklmnopqrstuvwxyz'
UPPERCASE_CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
NUMBERS = '0123456789'
SPECIAL_CHARS = '!@#$%^&*()_+-=[]{}|;:,.<>?'

#Create the core password generation logic.
def generate_password(length, is_complex):
    """
    Args:
        length (int): The desired length of the password.
        is_complex (bool): True for complex, False for simple.
    """
    #Based on the user's choice, combine the appropriate character sets.
    if is_complex:
        #Complex passwords use all character types.
        char_set = LOWERCASE_CHARS + UPPERCASE_CHARS + NUMBERS + SPECIAL_CHARS
    else:
        #Simple passwords use only lowercase and numbers.
        char_set = LOWERCASE_CHARS + NUMBERS

    #Use a list to build the password, then shuffle it.
    password_list = random.sample(char_set, length)

    #Convert the list back into a single string and return it.
    return "".join(password_list)

#This section handles getting input from the user.
def main():
    print("Welcome to the Password Generator!")
    #Get the desired password length from the user.
    while True:
        try:
            password_length = int(input("Enter desired password length (e.g., 12): "))
            if password_length > 0:
                break
            else:
                print("Length must be a positive number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    #Get the complexity choice from the user.
    while True:
        complexity_choice = input("Do you want a complex password? (yes/no): ").lower()
        if complexity_choice in ['yes', 'y']:
            is_complex = True
            break
        elif complexity_choice in ['no', 'n']:
            is_complex = False
            break
        else:
            print("Invalid choice. Please enter 'yes' or 'no'.")

    #Generate the password.
    generated_password = generate_password(password_length, is_complex)
    print(f"\nYour new password is: {generated_password}")

    #Add the export functionality.
    export_choice = input("Do you want to save this password to a file? (yes/no): ").lower()
    if export_choice in ['yes', 'y']:
        try:
            file_name = "totallynotpasswords.txt"
            #Use 'a' for append mode so we don't overwrite previous passwords.
            with open(file_name, 'a') as file:
                file.write(generated_password + "\n")
            print(f"Password successfully saved to '{file_name}'.")
        except IOError:
            print("Error: Could not save the password to the file.")

#Run the main function when the script is executed.
if __name__ == "__main__":
    main()
