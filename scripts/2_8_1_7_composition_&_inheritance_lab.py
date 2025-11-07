class Tires:
    def __init__(self, size):
        self.size = size
        self.__pressure = 0
        print('Tires {}\" ready for assembling.'.format(self.size))

    def get_pressure(self):
        return print('Tires were pumped with {} bar.'.format(self.__pressure))

    def pump(self, pressure):
        self.__pressure = pressure
        return print('Tires are pumping to {} bar.'.format(self.__pressure))


class Engine:
    def __init__(self, fuel_type):
        self.fuel_type = fuel_type
        print('Engine powered by {} ready for assembling.'.format(self.fuel_type))
        self.__state = 'Engine is not working.'

    def start(self):
        print('Starting the engine.')
        self.__state = 'Engine is working.'

    def stop(self):
        print('Stopping the engine.')
        self.__state = 'Engine is not working.'

    def get_state(self):
        return print(self.__state)


class Vehicle:
    def __init__(self, vin, engine, tires):
        self.vin = vin
        self.engine = engine
        self.tires = tires
        print('Car equipped with {}\" tires and engine powered by {} ready to go!'.format(self.tires.size,
                                                                                          self.engine.fuel_type))


city_tires = Tires(15)
city_tires.pump(2.2)
off_road_tires = Tires(18)
off_road_tires.pump(1.8)
electric_engine = Engine('electrical energy')
petrol_engine = Engine('white gasoline')
city_car = Vehicle('123QWE', electric_engine, city_tires)
all_terrain_car = Vehicle('456RTY', petrol_engine, off_road_tires)
city_car.engine.get_state()
city_car.engine.start()
city_car.engine.get_state()
city_car.engine.stop()
city_car.engine.get_state()
city_car.tires.get_pressure()
city_car.tires.pump(2.5)
city_car.tires.get_pressure()
