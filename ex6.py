class Foo:
    def __init__(self):
        self._x = 0
    
    # @x.setter
    # def x(self, value):
    #     if self.x > 0:
    #         self.x = value[len(value)-2 : len(value)]
        
    #     elif self.x < 0:
    #         self.x = -1
    
    @property        
    def x(self):
        return self._x
    
    @x.setter
    def x(self, value):
        if value >= 0:
            self._x = value % 100
        else:
            self._x = -1
    
obj = Foo()

print(obj.x)
obj.x = 1275
print(obj.x)
obj.x = -324
print(obj.x)