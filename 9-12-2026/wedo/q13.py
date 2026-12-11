waiting_visitors=int(input("Enter waiting visitors"))
opening_counters=int(input("Enter opening counters"))
if waiting_visitors>10:
    print("Open another counter")
elif waiting_visitors==0:
    print("Call supervisor")
