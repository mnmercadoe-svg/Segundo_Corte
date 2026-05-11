class Empleado:

    def __init__(self, nombre, sueldo_base):
        self.nombre = nombre
        self.__sueldo_base = sueldo_base   

    def get_sueldo_base(self):
        return self.__sueldo_base

   
    def set_sueldo_base(self, nuevo_sueldo):
        self.__sueldo_base = nuevo_sueldo

   
    def calcular_salario(self):
        return self.__sueldo_base



class EmpleadoFijo(Empleado):

    def calcular_salario(self):
        return self.get_sueldo_base()



class EmpleadoPorHoras(Empleado):

    def __init__(self, nombre, sueldo_base, horas_trabajadas):
        super().__init__(nombre, sueldo_base)
        self.horas_trabajadas = horas_trabajadas

    def calcular_salario(self):
        return self.get_sueldo_base() * self.horas_trabajadas



class EmpleadoTemporal(Empleado):

    def calcular_salario(self):
        return self.get_sueldo_base() * 0.8



empleado1 = EmpleadoFijo("Claire", 2000)
empleado2 = EmpleadoPorHoras("Jamie", 20, 80)
empleado3 = EmpleadoTemporal("Brianna", 1500)

empleados = [empleado1, empleado2, empleado3]

for empleado in empleados:
    print(f"{empleado.nombre} gana: {empleado.calcular_salario()}")