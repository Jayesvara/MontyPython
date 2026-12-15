active_ids = {"V01", "V02", "V04"}

for i in active_ids:
    print(i)

active_ids.add("V03")
active_ids.update({"V04", "V05"})
active_ids.remove("V02")
active_ids.discard("V09")

print("Final count:", len(active_ids))
print("Remaining IDs:", active_ids)
