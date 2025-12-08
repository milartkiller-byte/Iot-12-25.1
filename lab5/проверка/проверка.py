class human:
    def __init__(self, race):
        self.__race = race
        print(f"Human {self.__race} created.")

    def get_race(self):
        return self.__race 

man = human("Ukrainian") 


print(man.get_race())