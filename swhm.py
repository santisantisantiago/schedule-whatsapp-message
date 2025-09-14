import pywhatkit as pwk

print("\n-- SCHEDULE WHATSAPP MESSAGE --\n")

while True:
    phoneNumber = input("Enter phone number (including country code, for example: '+12154567890' for USA number): ")
    message = input("Write message to send: ")
    hour = int(input("Enter hour to send message (24 hour format): "))
    minute = int(input("Enter minute to send message: "))

    print("\n--- CONFIRMATION ---")
    print(f"Phone number: {phoneNumber}")
    print(f"Message: '{message}'")
    print(f"Time: {hour:02d}:{minute:02d}")
    print("-------------------")
    

    confirm = input("\nDo you want to send this message? (y/n): ")

    if confirm.lower() == 'y':
        try:
            pwk.sendwhatmsg(phoneNumber, message, hour, minute)
            print("Message scheduled successfully!")
            break
        except Exception as e:
            print(f"Error: {e} \nPlease try again.")
            continue
    elif confirm.lower() == "n":
        print("Message cancelled.")
        continue
    else:
        print("Invalid input, try again.")
        continue