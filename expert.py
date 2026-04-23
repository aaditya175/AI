print("CAR EXPERT ANALYSIS SYSTEM")

engine=input("Working(Y/N):")
if engine=="Y":
    print("car is working fine.")

else:
    brake=input("Working(Y/N):")
    tyre=input("punctured?(Y/N):")

    if engine=="N" and brake=="N":
        print("check brake")
    elif engine=="N" and tyre=="Y":
        print("check tyre")
    else:
        print("Car is fine")