import getpass
password = getpass.getpass("Enter your password: ")
#print('Your password is', len(password), 'characters long.')

def check_password_strength(password):
    score = 0

    #check length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        score += 0
    

    #check for uppercase letters 
    if any(c.isupper() for c in password):
        score += 1 
    
        #check for lowercase letters 
    if any(c.islower() for c in password):
        score += 1
    
        #check for numbers
    if any(c.isdigit() for c in password): 
        score += 1 
    

        #check for symbols
    if any(c in '!@#$%^&*?' for c in password):
        score += 1
    
    return score  

score = check_password_strength(password)   
if score <= 2:
    print('Password is weak.')
elif score == 3:
    print('Password is moderate.')
else:
    print('Password is strong.')