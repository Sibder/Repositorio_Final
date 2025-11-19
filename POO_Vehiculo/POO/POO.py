class Vehiculo:
    """Clase padre que representa un vehiculo generico"""
    
    def __init__(self, marca, modelo, ano):
        self.marca=marca
        self.modelo=modelo
        self.ano=ano
        self.velocidad=0
        self.encendido=False
    
    def encender(self):
        if not self.encendido:
            self.encendido=True
            print(f"{self.marca} {self.modelo} encendido")
        else:
            print("El vehiculo ya esta encendido")
    
    def apagar(self):
        if self.encendido:
            self.encendido=False
            self.velocidad=0
            print(f"{self.marca} {self.modelo} apagado")
        else:
            print("El vehiculo ya esta apagado")
    
    def acelerar(self, incremento):
        if self.encendido:
            self.velocidad+=incremento
            print(f"Acelerando a {self.velocidad} km/h")
        else:
            print("Primero debe encender el vehiculo")
    
    def frenar(self, decremento):
        if self.velocidad-decremento >= 0:
            self.velocidad-=decremento
        else:
            self.velocidad = 0
        print(f"Frenando a {self.velocidad} km/h")
    
    def obtener_info(self):
        return f"{self.marca} {self.modelo} ({self.ano})"


class Coche(Vehiculo):
    """Clase hija que representa un coche, hereda de Vehiculo"""
    
    def __init__(self, marca, modelo, ano, num_puertas, tipo_combustible):
        super().__init__(marca, modelo, ano)
        self.num_puertas=num_puertas
        self.tipo_combustible=tipo_combustible
        self.aire_acondicionado=False
    
    def encender_aire_acondicionado(self):
        if self.encendido:
            self.aire_acondicionado=True
            print("Aire acondicionado encendido")
        else:
            print("Primero debe encender el vehiculo")
    
    def apagar_aire_acondicionado(self):
        self.aire_acondicionado=False
        print("Aire acondicionado apagado")
    
    def obtener_info(self):
        info_base=super().obtener_info()
        return f"{info_base}-{self.num_puertas} puertas, {self.tipo_combustible}"


class Motocicleta(Vehiculo):
    """Clase hija que representa una motocicleta, hereda de Vehiculo"""
    
    def __init__(self, marca, modelo, ano, cilindrada, tipo_manillar):
        super().__init__(marca, modelo, ano)
        self.cilindrada=cilindrada
        self.tipo_manillar=tipo_manillar
        self.stand_central=True
    
    def levantar_stand_central(self):
        if self.stand_central:
            self.stand_central=False
            print("Stand central levantado")
        else:
            print("El stand central ya esta levantado")
    
    def bajar_stand_central(self):
        if not self.stand_central:
            self.stand_central=True
            print("Stand central bajado")
        else:
            print("El stand central ya esta bajado")
    
    def hacer_caballito(self):
        if self.encendido and self.velocidad>20:
            print("Picando la moto!")
        else:
            print("No se puede picar en estas condiciones, bro")
    
    def obtener_info(self):
        info_base=super().obtener_info()
        return f"{info_base}-{self.cilindrada}cc, manillar {self.tipo_manillar}"


class Camion(Vehiculo):
    """Clase hija que representa un camion, hereda de Vehiculo"""
    
    def __init__(self, marca, modelo, ano, capacidad_carga, num_ejes):
        super().__init__(marca, modelo, ano)
        self.capacidad_carga=capacidad_carga
        self.num_ejes=num_ejes
        self.remolque_acoplado=False
    
    def acoplar_remolque(self):
        if not self.remolque_acoplado:
            self.remolque_acoplado=True
            print("Remolque acoplado")
        else:
            print("Ya hay un remolque acoplado")
    
    def desacoplar_remolque(self):
        if self.remolque_acoplado:
            self.remolque_acoplado = False
            print("Remolque desacoplado")
        else:
            print("No hay remolque acoplado")
    
    def cargar_mercancia(self, peso):
        if peso<=self.capacidad_carga:
            print(f"Cargando {peso} kg de mercancia")
        else:
            print(f"Cuidad! Excede la capacidad maxima de {self.capacidad_carga} kg")
    
    def obtener_info(self):
        info_base=super().obtener_info()
        return f"{info_base}-{self.capacidad_carga}kg, {self.num_ejes} ejes"

def main():
    print("=== Ejemplo de herencia en vehiculos ===\n")
    
    mi_coche=Coche("Toyota", "Corolla", 2022, 4, "Gasolina")
    mi_moto=Motocicleta("Honda", "CBR600", 2021, 600, "deportivo")
    mi_camion=Camion("Volvo", "FH16", 2020, 25000, 3)
    
    vehiculos=[mi_coche, mi_moto, mi_camion]
    
    for vehiculo in vehiculos:
        print(f"\n--- Probando {vehiculo.obtener_info()} ---")
        vehiculo.encender()
        vehiculo.acelerar(30)
        
        if isinstance(vehiculo, Coche):
            vehiculo.encender_aire_acondicionado()
        elif isinstance(vehiculo, Motocicleta):
            vehiculo.levantar_stand_central()
            vehiculo.hacer_caballito()
        elif isinstance(vehiculo, Camion):
            vehiculo.cargar_mercancia(15000)
            vehiculo.acoplar_remolque()
        
        vehiculo.frenar(20)
        vehiculo.apagar()
        print("-" * 40)

if __name__=="__main__":
    main()

