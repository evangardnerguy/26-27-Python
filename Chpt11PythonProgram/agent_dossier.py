## Evan Gardner 12/3/26, Keeping a villain hidden
agentFirst = "Tomura"
agentLast = "Shigaraki"
agentNumber = 2170
clearanceText = " 216 "
missionCity = "Kamino"
codename = "SHIGARAKI"

# ================================
# Making the title and border
# ================================

title = "# TOP SECRET AGENT DOSSIER #"
border = "#" * (len(title) + 4)
print("\n\n")
print(border)
print(title.upper)
print(border + "\n")

print("Name:        " + agentFirst + " " + agentLast)
print("Codename:    " + codename)
print("Email:       " + agentFirst.lower() + "." + agentLast.lower() + "@agency.gov")
print("Initials:    " + agentFirst[0] + agentLast[0])
print("Last letter of last name: " + agentLast[len(agentLast) - 1])
print("Middle character of codename: " + codename[len(codename) // 2])