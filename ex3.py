MAX_MASS = 600
MIN_MASS = 300
MAX_VOLUME = 500
MIN_VOLUME = 100

fruits_tuple = (
    {"name": "apple", "shape" : "sphere", "mass" : 350, "volume" : 120},
    {"name": "apple", "shape" : "sphere", "mass" : 330, "volume" : 110},
    {"name": "mango", "shape" : "square", "mass" : 150, "volume" : 120},
    {"name": "lemon", "shape" : "sphere", "mass" : 300, "volume" : 100},
    {"name": "apple", "shape" : "sphere", "mass" : 500, "volume" : 250},
)

def fruits(fruits_tuple):
    output = {}
    
    for fruit in fruits_tuple:
        if not fruit['shape'] == "sphere":
            continue
        if not (300 <= fruit['mass'] <= 600):
            continue
        if not (100 <= fruit['volume'] <= 500):
            continue
            
        if fruit['name'] in output.keys():
            output[fruit['name']]  += 1
        else:
            output[fruit['name']]  = 1
    
    return output
    
        
print(fruits(fruits_tuple))