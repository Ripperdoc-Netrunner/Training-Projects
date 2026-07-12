'''
TRAVEL ASSISTANT PROJECT - HUNTER GOMEZ
---------------------------------------------------------------------------------------
This is a coding project to create a travel assistant. It will take inputs from a user,
and through a mix of loops and conditions, advise a client on destination and pricing.
This program currently offers two different destinations for a mountain and a beach getaway.
This is meant to be rudimentary and to show the use of if and while loops, and nesting.
'''

finalChoice = "N/A"

#Initial booking process start/stop
print("Welcome to Resort Booking. We offer mountain and beach getaway reccomendations.")
start = int(input("Do you want to begin getaway booking? To start the process press 1. To end Press 0: "))
while start == 1:
    
    print("Booking process active...")
    destination = input("Please enter destination type- use one keyword: Beach, Mountains ").lower()
    
    #Beach choice. Includes Pensacola and Miami
    if destination == "beach":
        print("Amazing choice! Go to Pensacola, Florida")
        choice = input("Would you like another option? Please enter YES or NO ").lower()
        if choice == "yes":
            print("Understood! Miami Beach is your final reccomendation ")
            finalChoice = 1
            break
        elif choice == "no":
            print("Great! Thank you")
            finalChoice = 2
            break
            
            
    #Mountain choice. Includes both Chamonix and Strasbourg    
    elif destination == "mountains":
        print("Amazing choice! Go to Chamonix, France")
        choice = input("Would you like another option? Please enter YES or NO ").lower()
        if choice == "yes":
            print("Understood! Strasbourg, France is your final reccomendation ")
            finalChoice = 3
            break
        elif choice == "no":
            print("Great! Thank you")
            finalChoice = 4
            break

#Flight associated location assingments.
if finalChoice == 1:
    finalChoice = "Miami, Florida"
elif finalChoice == 2:
    finalChoice = "Pensacola, Florida"
elif finalChoice == 3:
    finalChoice = "Strasbourg, France"
elif finalChoice == 4:
    finalChoice = "Chamonix, France"

#Exit booking system
else: print("Booking assistant exited. Passenger already knows destination")

#Displays final choice of location and begins gathering personal data
print("Your final choice is" , finalChoice, ", now lets get you booked for the flight: ")
name = input("Please enter your name: ").lower()

#Phone number validation system
forbidden = "!@#$%^&*()_+=[]}{|\,;:'`~"
phone = input("Phone number: Use the XXX-XXX-XXX format ")
while any(letter in forbidden for letter in phone):
    phone = input("Bad input, please re-enter your phone number: ")

#Final print of information
print("Current passenger profile: ")
print("Destination:" , finalChoice)
print("Passenger Name:" , name)
print("Passenger Phone Number:" , phone)