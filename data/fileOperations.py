with open("creditcard.csv","r") as f:
    header = f.readline().strip().split(".")
    print("Header:", header)

    for i in range(5):
        row=f.readline().strip().split(",")
        print(row)
