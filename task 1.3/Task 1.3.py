class Racer:
    def __init__(self, name):
        self.__tire = 100
        self.__fuel = 500
        self.name = name
        self.won = False

    def get_stats(self):
        return f"{self.name}'s tire health: {self.__tire}, fuel remaining: {self.__fuel}"

    def damage_tire(self, opp, num):
        if self.__tire - num <= 0:
            opp.win(self)
        else:
            self.__tire -= num

    def consume_fuel(self, num):
        if self.__fuel - num < 0:
            return True  # not enough fuel
        else:
            self.__fuel -= num
            return False

    def win(self, opp):
        print(f'{self.name} won!')
        print(self.get_stats())
        print(opp.get_stats())
        self.won = True
    
    #checks if the player can use any attack move
    def can_attack(self, off_dict):
        return any(self.__fuel >= cost for cost, _ in off_dict.values())
    
    #chaeck if the player can use any defensive tactic
    def can_defend(self, def_dict):
        for move, values in def_dict.items():
            fuel_cost = values[0]
            if self.__fuel >= fuel_cost:
                return True
        return False

    def offensive(self, opp, off_dict):
        while True:# while loop for invalid inputs
            if not self.can_attack(off_dict): #if he cant attack it skeps the turn
                print(f"{self.name} CANT ATTACK !!!")
                break
            move = input(f"{self.name}, choose your offensive move {list(off_dict.keys())}: ").lower().strip()
            if move in off_dict:
                fuel_cost, damage = off_dict[move]
                if self.consume_fuel(fuel_cost):
                    print("Not enough fuel!  Choose a different move.")
                else:
                    opp.defensive(self, type(opp).def_dict, damage)
                    break
            elif move == '': #skips the turn
                print(f'{self.name} SKIPPED THE TURN !!!')
                break
            else:
                print("Invalid move!")

    def defensive(self, opp, def_dict, dmg):
        while True: # while loop for invalid inputs
            if not self.can_defend(def_dict): #if he cant defend it skips the turn
                print(f'{self.name} CANT DEFEND !!!')
                self.damage_tire(opp,dmg)
                print(f'{opp.name} did {dmg} to {self.name}')
                break
            move = input(f"{self.name}, choose your defensive move {list(def_dict.keys())}: ").lower().strip()
            if move in def_dict:
                fuel_cost = def_dict[move][0]
                reduction = def_dict[move][1]

                if self.consume_fuel(fuel_cost):
                    print("Not enough fuel!")
                else:
                    if len(def_dict[move]) == 3:#checks if its a special defense tactic with limited uses
                        uses = def_dict[move][2]
                        if uses > 0:
                            dmg -= dmg * reduction
                            def_dict[move][2] -= 1
                            self.damage_tire(opp, dmg)
                            print(f'{opp.name} did {dmg} to {self.name}')
                            break
                        else:
                            print("No more uses left!")
                            continue
                    else:
                        dmg *= reduction
                        self.damage_tire(opp, dmg)
                        print(f'{opp.name} did {dmg} to {self.name}')
                        break
            elif move == '': #skips his defence
                print(f'{self.name} DINDT DEFEND !!!')
                self.damage_tire(opp, dmg)
                print(f'{opp.name} did {dmg} to {self.name}')
                break
            else:
                print("Invalid move!")


class Verstappen(Racer):
    off_dict = {
        'drs boost':[45,12],
        'red bull surge':[80,20],
        'precision turn':[30,8]
    }
    def_dict = {
        'brake late':[25,0.3],
        'ers deployment':[40,0.5,3]
    }

class Mostafa(Racer):
    off_dict = {
        'turbo start':[50,10],
        'mercedes charge':[90,22],
        'corner mastery':[25,7]
    }
    def_dict = {
        'slipstream cut':[20,0.4],
        'agressive block':[35,1,2]
    }

def race_starter(opp1, opp2):
    while not (opp1.won or opp2.won):
        if not opp1.can_attack(opp1.off_dict) and not opp2.can_attack(opp2.off_dict):
            #checks if the two players dont have enough fuel
            #then it decides the winner by whose tire health is the highest
            print("\nBoth racers are out of offensive fuel!")
            print("Final stats:")
            print(opp1.get_stats())
            print(opp2.get_stats())

            # Compare tire health
            tire1 = opp1._Racer__tire
            tire2 = opp2._Racer__tire

            if tire1 > tire2:
                opp1.win(opp2)
            elif tire2 > tire1:
                opp2.win(opp1)
            else:
                print("It's a draw!")
            break

        print(f"\n--- {opp1.name}'s Turn ---")
        opp1.offensive(opp2, type(opp1).off_dict)
        if opp1.won or opp2.won:
            break
        print(opp1.get_stats())
        print(opp2.get_stats())

        print(f"\n--- {opp2.name}'s Turn ---")
        opp2.offensive(opp1, type(opp2).off_dict)
        print(opp1.get_stats())
        print(opp2.get_stats())
        

mostafa = Mostafa('Mostafa')
verstappen = Verstappen('Verstappen')

race_starter(mostafa,verstappen)
