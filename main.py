from pprint import pprint
count=0
with open("example.txt", "r") as f:
    for l in f:
        rapport = [int(x) for x in l.split()]
        dec = []
        croi = []

        for i in range(len(rapport) - 1):
            if rapport[i] > rapport[i + 1] and rapport[i] - rapport[i + 1] < 4:
                dec.append(True)
            else:
                dec.append(False)
        for i in range(len(rapport) - 1):
            if rapport[i] < rapport[i + 1] and rapport[i + 1] - rapport[i] < 4:
                croi.append(True)
            else:
                croi.append(False)

        print(rapport, end="")
        if (dec[0] and all(dec)) or (croi[0] and all(croi)):
            print(" ==> safe")
            count+=1
        else:
            print(" ==> unsafe")
print ("Le Nombre de safe est: "+str(count))