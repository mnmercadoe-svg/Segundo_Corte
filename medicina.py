
class Persona:

    def __init__(self, nombre, edad, documento):
        self.__nombre = nombre
        self.__edad = edad
        self.__documento = documento

    
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    
    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        if nueva_edad > 0:
            self.__edad = nueva_edad
        else:
            print("La edad debe ser mayor que 0")


    @property
    def documento(self):
        return self.__documento

    @documento.setter
    def documento(self, nuevo_documento):
        self.__documento = nuevo_documento



class Paciente(Persona):

    def __init__(self, nombre, edad, documento, diagnostico):
        super().__init__(nombre, edad, documento)
        self.__diagnostico = diagnostico
        self.__historial = []

    def agregar_historial(self, entrada):
        self.__historial.append(entrada)

    def ver_historial(self):
        return self.__historial

    def ver_diagnostico(self):
        return self.__diagnostico

    def cambiar_diagnostico(self, nuevo_diagnostico):
        self.__diagnostico = nuevo_diagnostico



class Doctor(Persona):

    def __init__(self, nombre, edad, documento, especialidad):
        super().__init__(nombre, edad, documento)
        self.__especialidad = especialidad

    def ver_especialidad(self):
        return self.__especialidad

    def modificar_diagnostico(self, paciente, nuevo_diagnostico):

        if isinstance(paciente, Paciente):
            paciente.cambiar_diagnostico(nuevo_diagnostico)
            print("Diagnóstico actualizado")
        else:
            print("El objeto no es un paciente")



paciente1 = Paciente("Claire", 25, "12345", "Gripe")

doctor1 = Doctor("Jamie", 40, "98765", "Medicina General")


paciente1.agregar_historial("Consulta inicial")
paciente1.agregar_historial("Receta médica")


print("Paciente:", paciente1.nombre)
print("Diagnóstico:", paciente1.ver_diagnostico())
print("Historial:", paciente1.ver_historial())

print("Doctor:", doctor1.nombre)
print("Especialidad:", doctor1.ver_especialidad())

doctor1.modificar_diagnostico(paciente1, "Migraña")

print("Nuevo diagnóstico:", paciente1.ver_diagnostico())