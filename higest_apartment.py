def skyline(*args):
    if not args:
        return 0
    return max(args)

while True:
    user_input = input("Please insert height of apartments with spaces.")
    
    if not user_input.split():
        print("You did't insert height of apartment!, so the highest apartment is 0!")
    

    heights = [int(x) for x in user_input.split()]

    print(max(heights))

    break
