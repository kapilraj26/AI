college="JJ College of Engineering And Technology"
year=3
print("College Name:", college)
print("Year:", year)

attendance=int(input("Enter your attendance percentage:"))

if attendance>=75:
    print("You can write the exam")
else:
    print("Not eligible to write the exam")



topics=["library", "exam", "bus pass"]
for i in topics:
    print(i)


print("Hello! I am the College Bot.")
print("Type Bye to stop.")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Bot: Goodbye!")
        break

    elif user.lower() == "library":
        print("Bot: Library is open from 8:30 AM to 5 PM.")

    elif user.lower() == "bus":
        print("Bot: Apply for a bus pass at the transport office.")

    else:
        print("Bot: I do not know. Contact the office.")
