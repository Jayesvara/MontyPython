robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}
all_codes = robotics | electronics
shared_codes = robotics & electronics
robotics_only = robotics - electronics
electronics_only = electronics - robotics
sym_diff = robotics ^ electronics
print("All euipment codes:", all_codes)
print("Shared codes:", shared_codes)
print("Robotis exclusive:", robotics_only)
print("Electronics exclusive:", electronics_only)
print("Symmetic diference:", sym_diff)
print("Matche union of xclusives:", sym_diff == (robotics_only | electronics_only))
