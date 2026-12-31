class Train:
    def __init__(self, last_visited_city : str , weight_capacity: float, is_on_trip: bool):
        self.last_visited_city = last_visited_city
        self.weight_capacity = weight_capacity
        self.is_on_trip = is_on_trip
    
        
class Trip:
    all_cities = ("Arak", "Ardebil", "Urmia", "Isfahan", "Ahvaz", "Ilam", "Bojnurd",
                  "Bandar Abbas", "Bushehr", "Birjand", "Tabriz", "Tehran" , "Khorramabad")
    
    def __init__(self, train, destination_city, origin_city ):
        self.destination_city =  destination_city
        self.train = self.train_validation(train)
        self.origin_city =  self.origin_city_validation(origin_city)
        self.passengers = []
    
    
    def train_validation(self, train):
        if not isinstance(train, Train):
            raise Exception("This input is not a train")
        
        if train.is_on_trip :
            raise Exception("This train is not available")
        
        return train
    
    
    def origin_city_validation(self, origin_city):
        if origin_city not in Trip.all_cities:
            raise Exception("This input is not a verified city")

        if origin_city == self.destination_city:
            raise Exception("Origin and destination city can not be the same!")

        if origin_city != self.train.last_visited_city:
            raise Exception("This train is not available in this origin city")

        return origin_city
     
    def __call__(self):
        occupied_weight = sum([
            passenger.load_weight for passenger in self.passengers
        ])

        return self.train.weight_capacity - occupied_weight
    
    
class Passenger:
    
    def __init__(self, fullname, load_weight):
        self.fullname = fullname
        self.load_weight = load_weight
        
    def attend_trip(self, trip):
        if self in trip.passengers:
            raise Exception("Passenger is already attending this trip")
        
        if self.load_weight > trip():
            raise Exception("Heavy Load!")
        
        trip.passengers.append(self)
        
    def cancel_trip(self, trip):
        if self not in trip.passengers:
            raise Exception("This passenger is not attended in this trip")
        
        trip.passengers.remove(self)
        
    def __str__(self):
        return self.fullname


  
train_1 = Train("Khorramabad", 1000 , False)
# train_2 = Train("Ahvaz", 700 , True)


passenger_1 = Passenger("David Doe", 93)
passenger_2 = Passenger("John Doe", 76)


trip_1 = Trip(train_1, "Bushehr", "Khorramabad")
# trip_2 = Trip(train_2, "Tabriz", "Bandar Abbas")