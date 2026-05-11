
class Transporte:
    
    def tipo_transporte(self):
        print("Tipo de transporte general")


class Coche(Transporte):

    def tipo_transporte(self):
        print("Es un transporte terrestre")


class Avion(Transporte):

    def tipo_transporte(self):
        print("Es un transporte aéreo")


class Barco(Transporte):

    def tipo_transporte(self):
        print("Es un transporte marítimo")



coche = Coche()
avion = Avion()
barco = Barco()

coche.tipo_transporte()
avion.tipo_transporte()
barco.tipo_transporte()