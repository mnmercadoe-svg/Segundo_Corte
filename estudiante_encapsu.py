class Estudiante:
    def __init__(self,nombre , codigo):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__lista_notas = []
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        self.__nombre = valor
    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, valor):
        if valor.strip() == "" or not valor.isalnum():
            raise ValueError("Código inválido")
        self.__codigo = valor
    def agregar_nota(self, nota):
        if nota <0.0 or nota > 5.0:
            raise ValueError("Nota inválida")
        self.__lista_notas.append(nota)
    def calcular_promedio(self):
        if not self.__lista_notas:
            return 0.0
        return sum(self.__lista_notas) / len(self.__lista_notas)      
    def es_aprobado(self):
        return self.calcular_promedio() >= 3.0

estuidiante1 = Estudiante("Juan Perez", "12345")
estuidiante1.agregar_nota(4.0)  
estuidiante1.agregar_nota(3.5)
print(f"Nombre: {estuidiante1.nombre}")
print(f"Código: {estuidiante1.codigo}")
print(f"Promedio: {estuidiante1.calcular_promedio():.2f}")
print(f"¿Aprobado? {'Sí' if estuidiante1.es_aprobado() else 'No'}")   
