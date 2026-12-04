firstName = "Evan"
lastName = "Gardner"
gradYear = 2027
program = "Computer & Information Science"
motto = "Characters with top aura"
idText = " 4722 "

fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[len(lastName) - 1]

# user: first init + last name all lower + last 2 digits of grad year
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText[2] + yearText[3]

studentId = int(idText)
badgeNumber = studentId * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3) + chr(ord(initials[1]) + 3)

title = "★ Class of " + yearText + " ★"
border = "=" * (len(program) + 4)

print("\n\n")
print(border)
print(title.upper)
print(border + "\n")

print("Name:     " + fullName.upper())
print("Initials: " + initials + "   (last letter of last name: " + lastLetter + ")")
print("Username: " + username)
print("Program:  " + program) 
print(badgeLabel)
print("Motto:    \"" + motto + "\"")
print(border)
print("Secret Code: " + secretCode + "\nCode for " + initials[0] + " is " + str(firstCode) + ", next letter is " + nextLetter)
print("Saved to C:\\Badges\\" + username + ".txt")
print("The star symbol has Unicode code " + str(ord("★")))
print("Name length: " + str(len(fullName)))

print("\n\n")