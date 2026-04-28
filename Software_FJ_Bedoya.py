# ============================================
# SISTEMA DE GESTIÓN DE CLIENTES Y RESERVAS
# Autor: (luis Mariano)
# ============================================

from abc import ABC, abstractmethod
from datetime import datetime

# ============================================
# FUNCIÓN PARA REGISTRAR LOGS
# ============================================
def registrar_log(mensaje):
    """
    Guarda mensajes de error o eventos en un archivo de texto.
    """
    with open("logs.txt", "a") as archivo:
        archivo.write(f"{datetime.now()} - {mensaje}\n")

# ============================================
# EXCEPCIONES PERSONALIZADAS
# ============================================
class ErrorSistema(Exception):
    """Clase base para errores del sistema"""
    pass

class ErrorCliente(ErrorSistema):
    """Error relacionado con clientes"""
    pass

class ErrorServicio(ErrorSistema):
    """Error relacionado con servicios"""
    pass

class ErrorReserva(ErrorSistema):
    """Error relacionado con reservas"""
    pass

# ============================================
# CLASE ABSTRACTA BASE
# ============================================
class Entidad(ABC):
    """
    Clase abstracta que representa una entidad del sistema.
    """

    @abstractmethod
    def mostrar_info(self):
        """Método que deben implementar las clases hijas"""
        pass

# ============================================
# CLASE CLIENTE
# ============================================
class Cliente(Entidad):
    """
    Representa un cliente del sistema.
    Implementa encapsulación de datos.
    """

    def __init__(self, nombre, correo):
        try:
            # Validación de datos
            if not nombre:
                raise ErrorCliente("El nombre no puede estar vacío")

            if "@" not in correo:
                raise ErrorCliente("Correo inválido")

            # Atributos privados
            self.__nombre = nombre
            self.__correo = correo

        except Exception as e:
            registrar_log(str(e))
            raise

    def mostrar_info(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"

# ============================================
# CLASE ABSTRACTA SERVICIO
# ============================================
class Servicio(Entidad):
    """
    Clase abstracta que define un servicio.
    """

    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_costo(self, duracion, descuento=0):
        """
        Método abstracto para calcular el costo del servicio.
        """
        pass

# ============================================
# SERVICIOS ESPECÍFICOS (HERENCIA + POLIMORFISMO)
# ============================================

class ServicioSala(Servicio):
    """
    Servicio de alquiler de sala.
    """

    def calcular_costo(self, duracion, descuento=0):
        try:
            costo = duracion * 50
            return costo * (1 - descuento)
        except Exception as e:
            registrar_log(str(e))
            raise ErrorServicio("Error en cálculo de sala") from e

    def mostrar_info(self):
        return "Servicio: Sala"

class AlquilerEquipo(Servicio):
    """
    Servicio de alquiler de equipos.
    """

    def calcular_costo(self, duracion, descuento=0):
        try:
            costo = duracion * 30
            return costo * (1 - descuento)
        except Exception as e:
            registrar_log(str(e))
            raise ErrorServicio("Error en equipos") from e

    def mostrar_info(self):
        return "Servicio: Equipos"

class Asesoria(Servicio):
    """
    Servicio de asesoría especializada.
    """

    def calcular_costo(self, duracion, descuento=0):
        try:
            costo = duracion * 80
            return costo * (1 - descuento)
        except Exception as e:
            registrar_log(str(e))
            raise ErrorServicio("Error en asesoría") from e

    def mostrar_info(self):
        return "Servicio: Asesoría"

# ============================================
# CLASE RESERVA
# ============================================
class Reserva:
    """
    Representa una reserva de un servicio.
    """

    def __init__(self, cliente, servicio, duracion):
        try:
            if duracion <= 0:
                raise ErrorReserva("Duración inválida")

            self.cliente = cliente
            self.servicio = servicio
            self.duracion = duracion
            self.estado = "Pendiente"

        except Exception as e:
            registrar_log(str(e))
            raise

    def confirmar(self):
        """Confirma la reserva"""
        try:
            self.estado = "Confirmada"
            print("Reserva confirmada")
        except Exception as e:
            registrar_log(str(e))

    def cancelar(self):
        """Cancela la reserva"""
        try:
            self.estado = "Cancelada"
            print("Reserva cancelada")
        except Exception as e:
            registrar_log(str(e))

    def procesar(self):
        """
        Procesa la reserva y calcula el costo.
        Incluye manejo de excepciones completo.
        """
        try:
            costo = self.servicio.calcular_costo(self.duracion)
            print(f"Costo total: {costo}")

        except Exception as e:
            registrar_log(str(e))
            print("Error al procesar la reserva")

        finally:
            print("Fin del proceso\n")

# ============================================
# SIMULACIÓN DE OPERACIONES
# ============================================
def simulacion():
    """
    Ejecuta múltiples pruebas del sistema (válidas e inválidas)
    """

    # Cliente válido
    try:
        c1 = Cliente("Luis", "luis@email.com")
    except:
        pass

    # Cliente inválido
    try:
        c2 = Cliente("", "correo")
    except:
        pass

    # Servicios
    s1 = ServicioSala("Sala A")
    s2 = AlquilerEquipo("Proyector")
    s3 = Asesoria("Consultoría")

    # Reserva válida
    try:
        r1 = Reserva(c1, s1, 2)
        r1.confirmar()
        r1.procesar()
    except:
        pass

    # Reserva inválida
    try:
        r2 = Reserva(c1, s2, -1)
    except:
        pass

    # Reserva con descuento
    try:
        r3 = Reserva(c1, s3, 3)
        print("Costo con descuento:", s3.calcular_costo(3, 0.2))
        r3.procesar()
    except:
        pass

    # Cancelación
    try:
        r4 = Reserva(c1, s2, 1)
        r4.cancelar()
    except:
        pass

# ============================================
# EJECUCIÓN PRINCIPAL
# ============================================
if __name__ == "__main__":
    simulacion()