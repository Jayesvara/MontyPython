morning = {"101", "102", "103", "106"}
noon = {"103", "104", "105", "106"}

print("The set union is", morning | noon)
print("The intersection is", morning & noon)
print("morning exclusive is", morning - noon)
print("The noon exclusive is", noon - morning)
print("Symmetric difference is", morning ^ noon)