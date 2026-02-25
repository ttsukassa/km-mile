while True:
    print( "enter 'q' to quit or any other key to continue")
    k= input()
    if k == 'q':
        print( "see ya soon")
        break
    print(" enter a valid distance in km (or 'q' to quit)")
    user_input = input()
    if user_input.lower() == 'q':
        print("see ya soon")
        break
    km = float(user_input)
    while km < 0: 
        print("enter a valid distance plz (or 'q' to quit)")
        user_input = input()
        if user_input.lower() == 'q':
            print( "see ya soon")
            break
        km = float(user_input)
    else:
        d=km*0.621371
        print("distance in miles is : ", d)
