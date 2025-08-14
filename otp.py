#otp

server_otp = "3103"

is_valid_otp = False

for i in range(3):

    user_otp = int(input("Enter your otp:"))

    if server_otp == user_otp:

        is_valid_otp = True

        print("Successfully logged in")

        break

if is_valid_otp == False:

    print("Unable to login")
    
        