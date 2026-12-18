while True:
    print("1. Hours to minutes")
    print("2. Minutes to seconds")
    print("3. Seconds to minutes")
    print("4. Exit")
    c=int(input())
    if c==4:
        break
    elif c<1 or c>4:
        print("Invalid choice")
    else:
        n=int(input())
        while n<0 or n>10000:
            print("Invalid value")
            n=int(input())
        if c==1:
            print(n*60,"minutes")
        elif c==2:
            print(n*60,"seconds")
        elif c==3:
            print(n//60,"minutes and",n%60,"seconds")