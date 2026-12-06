
class Body:
    def __init__(self, mass, temperature, heat_capacity):

        if mass <= 0:
            raise ValueError('Mass must be greater than 0.')
        if temperature < 0:
            raise ValueError('Temperature must be 0 or greater.')
        if heat_capacity <= 0:
            raise ValueError('Heat capacity must be greater than 0.')
        
        self.mass = mass
        self.temperature = temperature
        self.heat_capacity = heat_capacity



    def add_heat(self, heat):
        self.temperature += heat / (self.mass * self.heat_capacity)
        return self.temperature



if __name__ == '__main__':
    body = Body(100, 200, 0.15)

    temperature_after_heat = body.add_heat(20)
    print(f'Temperature after adding 20 J: {temperature_after_heat} °C')

    temperature_after_heat = body.add_heat(-40)
    print(f'Temperature after removing 40 J: {temperature_after_heat} °C')