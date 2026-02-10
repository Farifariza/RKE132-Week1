print ("Hello,world!")
#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi

#algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi!>"
#Lõpp

""" first_name = input("Enter your first name:")

#f-string
print(f"Hello,{first_name}!") """

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitab teda nime ja perekonnanimega.
first_name = input ("Enter your first name:")
last_name = input ("Enter your last name:")
print(f"Hello,{first_name} {last_name}!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitab teda nime ja perekonnanimega.
full_name = input("Enter your first and last name: ")
first_name, last_name = full_name.split()

print(f"Hello, {first_name} {last_name}!")
