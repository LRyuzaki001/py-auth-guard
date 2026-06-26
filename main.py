import hashlib
import datetime
import socket
import re
import getpass
import time
import os

# find the directory with your main.py is.
base_dir = os.path.dirname(os.path.abspath(__file__))

#Linking files in the same directory
archive_users = os.path.join(base_dir, 'users.txt')
archive_log = os.path.join(base_dir, 'access_log.txt')

# Initializing core files: access logs and data storage setup
if not os.path.exists(archive_users):
    with open(archive_users, 'w', encoding='utf-8') as f:
        pass
    print(f'[{archive_users}] not found. File created sucessfully.')

if not os.path.exists(archive_log):
    with open(archive_log , 'w', encoding='utf-8') as f:
        pass
    print(f'[{archive_log}] not found. File created sucessfully.')

# Function to verify if the password is strong based on certain criteria
def verify_strong_password(password):
    criteria_messages = {
        'length': 'At least 12 characters long',
        'uppercase': 'Contains at least one uppercase letter',
        'lowercase': 'Contains at least one lowercase letter',
        'digit': 'Contains at least one digit',
        'special': 'Contains at least one special character (!@#$%^&*()-+)'
    }

    relatory = {
        'length':len (password) >= 12,
        'uppercase':bool(re.search(r'[A-Z]', password)),
        'lowercase':bool(re.search(r'[a-z]', password)),
        'digit':bool(re.search(r'\d', password)),
        'special':bool(re.search(r'[!@#$%^&*()-+]', password))
    }
    
    is_valid = all(relatory.values())

# Verify if all criteria are met for a strong password and return the relatory with the results
    if is_valid:
        relatory['valid'] = True

    else:
        print('\nPassword does not meet the following criteria:')
        for key, met in relatory.items():
            if not met:
                print(criteria_messages[key])
        print('Registration failed. Returning to menu...')
        
        relatory['valid'] = False
    return relatory

def log_event(user_input, ip_local):
    with open(archive_log, 'a') as f:
        f.write(f'User {user_input} locked out after 3 failed attempts [IP: {ip_local}] at {datetime.datetime.now()}.\n')

def lockout_user():
    lockout_time = 30
    print('You are locked out for 30 seconds.')
    print(f'System temporarily locked. Please wait {lockout_time} seconds...')
    time.sleep(lockout_time)
    attempts = 0 # Reset attempts after lockout period
    time.sleep(1) # Adding a small delay before allowing the next login attempt
    return attempts
    
def log_registration(user, ip_local):
    with open(archive_log , 'a') as f:
        f.write(f'{user} registered [IP: {ip_local}] at {datetime.datetime.now()}.\n')

def verify_ip_address(ip_local):
    open (archive_log, 'a').close()
    now = datetime.datetime.now()
    time_limit = now - datetime.timedelta(minutes=5) # Define a time limite of 5 minutes for checking failed login attempts
    fails = 0

    with open(archive_log, 'r') as file:
        for line in file:
            # Filtering log entries for failed login attempts
            if 'Failed login attempt' in line and f'[IP: {ip_local}]' in line:
                try:
                    parts = line.strip().split(' at ')
                    string_date = parts[-1].rstrip('.') # Remove end point
                    log_time = datetime.datetime.strptime(string_date, '%Y-%m-%d %H:%M:%S.%f')
                    if log_time >= time_limit:
                        fails += 1

                except ValueError:
                    continue
    if fails >= 10: # If there are 10 or more failed login attempts from the same IP address within the last 5 minutes, consider it suspicious activity
        return True
    return False

while True:
    # Welcome message and options for login or registration
    print('\n====================================')
    print('Welcome!')
    print('Please, select an option.')
    print('1. Login')
    print('2. Register')
    print('3. Exit System')
    print('====================================')

    # Select options for login or register
    option = str(input('Option: '))

    # Get the local IP address for logging purposes
    ip_local = socket.gethostbyname(socket.gethostname())

    # Current User
    current_user = 'Anonymous'

    # Login process with 3 attempts and logging of successful and failed attempts
    if option == '1':

        # Verify the IP address of the user and log any suspicious activity 
        if verify_ip_address(ip_local):
            print('\n Suspicious activity detected from your device. Suspect brute-force attack.')
            print('Wait 5 minutes before trying to login again.')
            time.sleep(300) # Wait for 5 minutes before allowing the next login attempt
            continue

        success_login = False
        attempts = 0

        # Implementing a loop for login attempts with a maximum of 3 attempts 
        while attempts < 3 and not success_login:
            print('Input your username, or press 0 to exit.')
            user_input = str(input('User: '))
            if user_input == '0':
                print('Exiting ...')
                break
            
            password = getpass.getpass('Password: ')

            with open(archive_users, 'r') as file:
                for line in file:
                    user, hashed_password = line.strip().split(':')
                    if user == user_input and hashed_password == hashlib.sha256(password.encode()).hexdigest():
                        current_user = user_input
                        success_login = True
                        break
            
            # Log successful
            if success_login:    
                print('Login successful!')
                with open(archive_log, 'a') as f:
                    f.write(f'{current_user} logged in successfully [IP: {ip_local}] at {datetime.datetime.now()}.\n')
        
            # Log failed, login attempts and implement lockout mechanism after 3 failed attempts
            else:
                print('Invalid user or password.')
                with open(archive_log, 'a') as f:
                    f.write(f'Failed login attempt for user {user_input} [IP: {ip_local}] at {datetime.datetime.now()}.\n')    
                attempts += 1
                
                # Verify the IP adress of the user and log any suspicious activity
                if attempts >= 3 and not success_login and ip_local:
                    print('Too many failed attempts. Access denied.')
                    log_event(user_input, ip_local)
                    attempts = lockout_user()
                    break # Exit the login loop after lockout period

    # Registration process with checking for existing users and logging of registrations
    elif option == '2':
        print('Input your username, or press 0 to exit.')
        user = str(input('User: '))
        if user == '0':
            print('Exiting ...')
            break

        if not user:
            print('username cannot be empty. Please try again.')
            continue

        user_exists = False
        with open(archive_users, 'r') as file:
            for line in file:
                if not line.strip() or ':' not in line: continue # Skip empty lines and lines without the expected format
                existing_user, _ = line.strip().split(':', 1)
                if existing_user == user:
                    user_exists = True
                    break
        if user_exists:
            print('User already exists. Please choose a different username.')
            continue

        password = getpass.getpass('Password: ')

        password_check = verify_strong_password(password)
        if not password_check['valid']:
            continue

    # Check if the user already exists
        with open(archive_users, 'r') as file:
            for line in file:
                if not line.strip(): 
                    continue # Skip empty lines
                existing_user, _ = line.strip().split(':')
                if existing_user == user:
                    user_exists = True
                    break
        
        with open(archive_users, 'a') as file:
            file.write(f'{user}:{hashlib.sha256(password.encode()).hexdigest()}\n')
        print('Registration successful!')
        
        with open(archive_log, 'a') as f:
            f.write(f'{user} registered [IP: {ip_local}] at {datetime.datetime.now()}.\n')

    # Logout process with logging of logout events
    if current_user != 'Anonymous':
        print('Press 1 to logout.')
        logout_option = str(input('Option: '))
        if logout_option == '1':
            print('Logged out successfully!')
            with open(archive_log, 'a') as f:
                f.write(f'{current_user} logged out [IP: {ip_local}] at {datetime.datetime.now()}.\n')
            current_user = 'Anonymous'
            attempts = 0 # Reset login attempts after logout

    # Exit system option
    elif option == '3':
        print('Exiting system...')
        exit()
