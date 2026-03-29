# coding utf-8

def speak(personnage, message):
    print("{} : {}".format(personnage, message))

def bye():
    print("Goodbye :)")

# TEST OF FILE
if __name__=="__main__":
    print("Isolated test of player_module")
    speak("Cherif", "Hello")
    bye()