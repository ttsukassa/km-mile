while True:
    print("enter 'q' to quit or any other key to continue")
    k = input()
    if k == 'q':
        print("come back soon")
        break
    print("enter a valid distance in km")
    km = float(input())
    while km < 0: 
        print("enter a valid distance plz")
        km = float(input())
    d = km * 0.621371
    print("distance in miles is : ", d)
