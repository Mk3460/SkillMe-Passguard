import getpass
password = getpass.getpass("Enter your password: ")
#print('Your password is', len(password), 'characters long.')

def check_password_length(password):
    score = 0

    #check length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    return score
    

    #check for uppercase letters 
def check_password_uppercase(password):
    if any(c.isupper() for c in password):
        return 1
    return 0
    

        #check for lowercase letters 
def check_password_lowercase(password):
    if any(c.islower() for c in password):
        return 1
    return 0
    
    
        #check for numbers
def check_password_numbers(password):
    if any(c.isdigit() for c in password): 
        return 1
    return 0

        #check for symbols
def check_password_symbols(password):
    if any(c in '!@#$%^&*?' for c in password):
        return 1
    
    return 0


def check_password_strength(password):
    score = 0
    score += check_password_length(password)
    score += check_password_uppercase(password)
    score += check_password_lowercase(password)
    score += check_password_numbers(password)
    score += check_password_symbols(password)
    return score

score = check_password_strength(password)
if score <= 2:
    print('Password is weak.')
elif score == 3:
    print('Password is medium.')
else:
    print('Password is strong.') 

if not check_password_uppercase(password):
    print(" Tip: Add uppercase letters to your password.")
if not check_password_lowercase(password):
    print(" Tip: Add lowercase letters to your password.")
if not check_password_numbers(password):
    print(" Tip: Add numbers to your password.")
if not check_password_symbols(password):
    print(" Tip: Add symbols to your password.")
if len(password) < 12:
    print(" Tip: Make your password longer (at least 12 characters).")   