from pprint import pprint
count=0
with open("example.txt", "r") as f:
    for l in f:


        rapporti = [int(x) for x in l.split()]

        for i in range(len(rapporti)):
            rapport=rapporti.copy()
            rapport.pop(i)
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

            if (dec[0] and all(dec)) or (croi[0] and all(croi)):
                count+=1
                break





print ("Le Nombre de safe est: "+str(count))