
class Player:
    def __init__(self, name, level):
        self.name = name
        self.level = level

    def whois(self):
        print("{} ({})".format(self.name, self.level))
