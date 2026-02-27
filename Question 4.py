#List Mutable
lineup = ["Smith", "Jones", "Brown"]

print("Before change:")
print(lineup)
print("ID:", id(lineup))

# Modify element inside the list
lineup[0] = "Rodriguez"

print("\nAfter change:")
print(lineup)
print("ID:", id(lineup))

#String Immutable

jersey = "SMITH"

print("Before change:")
print(jersey)
print("ID:", id(jersey))

# Create modified version
jersey = "R" + jersey[1:]

print("\nAfter change:")
print(jersey)
print("ID:", id(jersey))