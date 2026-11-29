#makes a class for the car
class Car:
  #ung movement ng car
  def move(self):
    print("The car drives on the road.")
# class for the boat
class Boat:
  #movement ng boat
  def move(self):
    print("The boat sails on water.")
#class for the drone
class Drone:
  #movement ng drone
  def move(self):
    print("The drone flies in the sky.")
#the function that calls the move of any vehicle
def start_trip(vehicle):
  vehicle.move()
#makes the objects
car= Car()
boat=Boat()
drone=Drone()
#calls the function for every object
start_trip(car)
start_trip(boat)
start_trip(drone)
