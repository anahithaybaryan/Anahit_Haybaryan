import random

print("\n----  Choose one of the templates  ----")
print("\n1 - Hospital Story")
print("2 - Camp Story")
print("3 - Castle Story")

choice = input("\n1, 2 or 3?: ")

if  choice == "1":
        number = input("Input a number:")
        measureoftime = input("Input a measure of time:")
        modeoftransportation = input("Input a mode of transportation:")
        adjective = input("Input an adjective:")
        adjective2 = input("Input an adjective:")
        noun = input("Input a noun:")
        color = input("Input a color:")
        partofthebody = input("Input a part of the body:")
        verb = input("Input a verb:")
        number2 = input("Input a number:")
        noun2 = input("Input a noun:")
        noun3 = input("Input a noun:")
        partofthebody2 = input("Input a part of the body:")
        noun4 = input("Input a noun:")
        adjective3 = input("Input an adjective:")
        sillyword = input("Input a silly word:")

        print("\n Result \n")

        print("It was about ", number, " ", measureoftime, " ago when I arrived at the hospital in a ", modeoftransportation, ". The hospital is a/an ", adjective, " place, there are a lot of ", adjective2, " ", noun, " here. There are nurses here who have ", color, " ", partofthebody, ". If someone wants to come into my room I told them that they have to ", verb, " first. I’ve decorated my room with ", number2, " ", noun2, ". Today I talked to a doctor and they were wearing a ", noun3, " on their ", partofthebody2, ". I heard that all doctors ", verb, " ", noun4, " every day for breakfast. The most ", adjective3, " thing about being in the hospital is the ", sillyword, " ", noun, " ! ", sep = "" )

elif choice == "2":
        propernoun = input("Input a proper noun(person's name):")
        noun = input("Input a noun:")
        adjective = input("Input an adjective(feeling):")
        verb = input("Input a verb:")
        adjective2 = input("Input an adjective(feeling):")
        animal = input("Input an animal:")
        verb2 = input("Input a verb:")
        color = input("Input a color:")
        verbing = input("Input a verb ending in ing:")
        adverbly = input("Input an adverb ending in ly:")
        number = input("Input a number:")
        measureoftime = input("Input a measure of time:")
        sillyword = input("Input a silly word:")
        noun2 = input("Input a noun:")

        print("\n Result \n")

        print("This weekend I am going camping with ", propernoun, ". I packed my lantern, sleeping bag, and ", noun, ". I am so ", adjective, " to ", verb, " in a tent. I am ", adjective2, " we might see a(an) ", animal, ", I hear they’re kind of dangerous. While we’re camping, we are going to hike, fish, and ", verb2, ". I have heard that the ", color, " lake is great for ", verbing, ". Then we will", adverbly, " hike through the forest for ", number, " ", measureoftime, ". If I see a ", color, " ", animal, " while hiking, I am going to bring it home as a pet! At night we will tell ", number, " ", sillyword, " stories and roast ", noun2, " around the campfire!!", sep = "")

elif choice == "3":
        name = input("Input a person  name:")
        adjective = input("Input an adjective:")
        color = input("Input a color:")
        animal = input("Input an animal:")
        place = input("Input a place:")
        adjective2 = input("Input an adjective:")
        magicalcreature = input("Input a magical creature(prular):")
        adjective3 = input("Input an adjective:")
        magicalcreature2 = input("Input magical creature(prular):")
        roominahouse = input("Input a room in a house:")
        noun = input("Input a noun:")
        noun2 = input("Input a noun:")
        noun3 = input("Input a noun(prular):")
        adjective4 = input("Input an adjective:")
        noun4 = input("Input a noun(prular):")
        number = input("Input a number:")
        measureoftime = input("Input a measure of time:")
        verb = input("Input a verb(ending in ing):")
        adjective5 = input("Input an adjective:")
        noun5 = input("Input a noun:")

        print("\n Result \n")

        print("Dear ",name, ", I am writing to you from a ", adjective, " castle in an enchanted forest. I found myself here one day after going for a ride on a ", color, " ", animal, " in ", place, ". There are ", adjective2, " ", magicalcreature, " and ", adjective3, " ", magicalcreature2, " here! In the ", roominahouse, " there is a pool full of ", noun, ". I fall asleep each night on a ", noun2, " of ", noun3, " and dream of ", adjective4, " ", noun4, ". It feels as though I have lived here for ", number, " ", measureoftime, ". I hope one day you can visit, although the only way to get here now is ", verb, " on a ", adjective5, " ", noun5, "!!", sep = "")


else:
        print("Invalid choice:(")
