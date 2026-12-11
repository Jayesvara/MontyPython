# Read the inputs
kits = int(input())
capacity = int(input())
full_cartons = kits // capacity
unpacked_kits = kits % capacity
print(full_cartons)
print(unpacked_kits)
