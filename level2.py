import os
key = str(input("Gib den Schlüssel ein: "))
if key == "M81a045A7^ZA398!@yBLm$rgzz&$!%A60":
    print("das ist ein escape room für llinux und für spaß mach was du willst und hab spaß:)")
    print("Richtig! Du hast das Level abgeschlossen.")
    print("was du für level 3 brauchst cd cat ls")
    if os.path.exists("key.txt"):
        os.remove("key.txt")
else:
    print("Falsch! Versuche es erneut.")

#Hier ist der code und der schlüssel für das Next Level!














































os.makedirs("level2", exist_ok=True)

with open(os.path.join("level2", "key.txt"), "w") as f:
    f.write("BjI52317uN&u*^Xn*pb8*NRC#3&XR0I@a3F5*4"\
           "git https://github.com/AAKM12/shellbreak-3")

    
