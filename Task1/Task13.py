import math
import random

class Driver :
    def __init__(self,Name,Car,DefensiveMoves, OffensiveMoves):
        self.Name = Name
        self.Car = Car
        self.DefensiveMoves = DefensiveMoves
        self.OffensiveMoves = OffensiveMoves

    def getMove(self,Moves):
      valid = [
            m for m in Moves
            if m.getUses() > 0 and m.FuelCost <= self.Car.getFuel()
        ]
      return random.choice(valid) if valid else None
    
    def addOffensiveMove(self, move):
        self.OffensiveMoves.append(move)
    def addDefensiveMove(self, move):
        self.DefensiveMoves.append(move)    
    def getEitherMove(self):
        return random.choice([self.getMove(self.OffensiveMoves), self.getMove(self.DefensiveMoves)]) 
    
    def applyMove(self, Move ,Car):
        if isinstance(Move, OffensiveMove):
            Car.decTireHealth(Move.getTireImpact())
            self.Car.updateFuel(Move.getFuelCost())
        elif isinstance(Move, DefensiveMove):
           if Car.getFuel() <= 0: 
                raise ValueError("Not enough fuel to perform this move.")
           else:           
             self.Car.updateFuel(Move.FuelCost)
             self.Car.incTireHealth(Move.getDamageReduction())
        Move.decUses()
         

class Car :

    def __init__(self,Name):
        self.Name = Name
        self.TireHealth = 100
        self.Fuel = 500
        self.Damage = 0

    def getTireHealth(self):
        return self.TireHealth
    
    def getFuel(self):
        return self.Fuel
    
    def decTireHealth(self, damage):
        self.TireHealth -= damage
        if self.TireHealth < 0:
            self.TireHealth = 0
        self.Damage = damage

    def incTireHealth(self,DamageReduction):
        self.TireHealth +=   self.Damage * DamageReduction / 100

    def updateFuel(self, value):
        self.Fuel -= value    

class Move :
    def __init__(self,FuelCost,uses,Description):
        self.FuelCost = FuelCost
        self.uses = uses
        self.Description = Description

    def getFuelCost(self):
        return self.FuelCost    
    def getUses(self):
        return self.uses    
    def decUses(self):
        if self.uses > 0:
            self.uses -= 1
        else:
            raise ValueError("No uses left for this move.")
        
class OffensiveMove(Move):
    def __init__(self, FuelCost, Uses, Description, TireImpact):
        super().__init__(FuelCost, Uses, Description)
        self.TireImpact = TireImpact
    def getTireImpact(self):
        return self.TireImpact
    
    
class DefensiveMove(Move):
    def __init__(self, FuelCost, uses, Description, DamageReduction):
        super().__init__(FuelCost, uses, Description)
        self.DamageReduction = DamageReduction
    def getDamageReduction(self):
        return self.DamageReduction
    
        
class DRSboost(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=45, Uses=math.inf, Description="DRS Boost", TireImpact=12)

class RedbullSurge(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=80, Uses=math.inf, Description="RedbullSurge", TireImpact=20)

class PrecisionTurn(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=30, Uses=math.inf, Description="PrecisionTurn", TireImpact=8)                

class TurboStart(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=50, Uses=math.inf, Description="TurboStart", TireImpact=10)

class MercedesCharge(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=90, Uses=math.inf, Description="MercedesCharge", TireImpact=22)

class CornerMastery(OffensiveMove):
    def __init__(self):
        super().__init__(FuelCost=25, Uses=math.inf, Description="CornerMastery", TireImpact=7)                        

class BrakeLate(DefensiveMove):
    def __init__(self):
        super().__init__(FuelCost=25, uses=math.inf, Description="BrakeLate", DamageReduction=30) 

class ErsDeployment(DefensiveMove):
    def __init__(self):
        super().__init__(FuelCost=40, uses=3, Description="ErsDeployment", DamageReduction=50) 

class SlipStreamCut(DefensiveMove):
    def __init__(self):
        super().__init__(FuelCost=20, uses=math.inf, Description="SlipStreamCut", DamageReduction=40)  

class AgressiveBlock(DefensiveMove):
    def __init__(self):
        super().__init__(FuelCost=45, uses=2, Description="AgressiveBlock", DamageReduction=100) 

class Race:
    def __init__(self, drivers):
        self.drivers = drivers
       
    def ready(self):
        for driver in self.drivers:
            print(f"{driver.Name} is ready with {driver.Car.Name}. Tire Health: {driver.Car.getTireHealth()}, Fuel: {driver.Car.getFuel()}")
        self.start_race()

    def start_race(self):
       while True:     
        driver1= self.getDrivers()
        while True:
            driver2=self.getDrivers()
            if driver1 != driver2:
                break

        move1=driver1.getMove(driver1.OffensiveMoves)
        move2=driver2.getEitherMove()

        if move1 is None or move2 is None:
            print("No valid moves available")
            return
        
        driver1.applyMove(move1, driver2.Car)
        self.print_stats(driver1, move1, driver2.Car)

        if driver2.Car.getTireHealth() == 0:
            print(f"{driver1.Name}has won the race!")
            return
        
        driver2.applyMove(move2, driver1.Car)
        self.print_stats(driver2, move2, driver1.Car)

        if driver1.Car.getTireHealth() == 0:
            print(f"{driver2.Name}has won the race!")
            return

    def getDrivers(self):
        return random.choice(self.drivers)        
    
    def print_stats(self,driver,move,Car):
            print(f"{driver.Name} , Performed the move {move.Description},Tire Health: {driver.Car.getTireHealth()}, Fuel: {driver.Car.getFuel()}")
            print(f"Tire Health  of opponets Car :{Car.getTireHealth()}, Fuel of opponents Car: {Car.getFuel()}")
            print("--------------------------------------------------")

Car1 = Car("Car1")
Car2 = Car("Car2")
Driver1 = Driver("Hassan Mostafa", Car1, DefensiveMoves=[SlipStreamCut()], OffensiveMoves=[TurboStart()])
Driver2 = Driver("Max Verstappen", Car2, DefensiveMoves=[BrakeLate()], OffensiveMoves=[DRSboost()])
Driver1.addOffensiveMove(MercedesCharge())
Driver1.addOffensiveMove(CornerMastery())
Driver1.addDefensiveMove(AgressiveBlock())
Driver2.addOffensiveMove(RedbullSurge())
Driver2.addOffensiveMove(PrecisionTurn())
Driver2.addDefensiveMove(ErsDeployment())
race = Race([Driver1, Driver2])
race.ready()