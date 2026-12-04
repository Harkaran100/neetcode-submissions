class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.big = big
        self.medium = medium
        self.small = small
        self.hashMap = {
            1: self.big,
            2: self.medium,
            3: self.small
        }
        

    def addCar(self, carType: int) -> bool:
        if self.hashMap[carType] == 0:
            return False
        self.hashMap[carType] -= 1
        return True
