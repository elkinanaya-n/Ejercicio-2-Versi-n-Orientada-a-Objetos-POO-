# Ejercicio-2-Versi-n-Orientada-a-Objetos-POO-

El objetivo es refactorizar el paquete anterior utilizando Clases y Objetos. Deberá eliminar las variables globales y aplicar Encapsulamiento.

# Requerimientos Funcionales
## Clase Turtle: Toda la lógica debe estar dentro de una clase Tortuga.
## Encapsulamiento: El estado (posicion_x) debe ser un atributo de instancia (self.posicion_x), inicializado en 0 en el constructor. Prohibido usar global.
## Interfaz de Objetos: El usuario debe importar la Clase:
from mini_turtle_oo import Tortuga
## Independencia: Se debe poder crear múltiples tortugas (objetos) que mantengan sus posiciones de forma independiente.

# Estructura de Archivos:

mini_turtle_oo_task/
├── mini_turtle_oo/
│   ├── __init__.py
│   └── turtle_class.py
├── main.py
└── ... (otros archivos opcionales)

1. Clase (turtle_class.py)
Debemos definir la class Tortuga (o Turtle si prefieres el nombre en inglés), usar __init__ para inicializar self.posicion_x, y convertir las funciones en métodos (usando self).

# mini_turtle_oo/turtle_class.py

class Tortuga:
    """
    Clase Tortuga. Contiene la lógica y el estado de un dibujante.
    """

    def __init__(self):
        """
        Inicializa el estado (posicion_x) a 0.
        (Encapsulamiento aplicado: el estado es un atributo de instancia).
        """
        # 1. El estado debe ser un atributo de instancia
        self.posicion_x = 0
        print(f"Tortuga creada en Posición X: {self.posicion_x}")

    def adelante(self):
        """Mueve la tortuga 'adelante'."""
        self.posicion_x += 1
        print(f"[ID: {id(self)}] ADELANTE -> Posición X: {self.posicion_x}")

    def abajo(self):
        """Mueve la tortuga 'abajo' (simula movimiento vertical)."""
        print(f"[ID: {id(self)}] ABAJO -> Posición X: {self.posicion_x}")

    def reiniciar(self):
        """Resetea la posición X de la tortuga a 0."""
        self.posicion_x = 0
        print(f"[ID: {id(self)}] REINICIO -> Posición X: 0")

    def obtener_posicion(self):
        """Método de ayuda para verificar el estado interno."""
        return self.posicion_x
      

2. Interfaz (__init__.py)
El archivo de interfaz debe exponer la class Tortuga para que el usuario pueda importarla.

# mini_turtle_oo/__init__.py

# Importamos la clase definida en el archivo turtle_class.py
from .turtle_class import Tortuga

# Exponemos solo la clase requerida
__all__ = ["Tortuga"]


3. Prueba (main.py)
La parte más importante es crear dos objetos (t1 y t2) y demostrar que sus movimientos no interfieren entre sí.

# main.py

# Interfaz de Objetos: El usuario debe importar la Clase
from mini_turtle_oo import Tortuga

print("--- 🐢 Creación de Múltiples Objetos ---")
# Creamos dos objetos (t1 y t2) que mantendrán sus posiciones independientes
t1 = Tortuga()
t2 = Tortuga()
print(f"Tortuga 1 (t1) ID: {id(t1)}")
print(f"Tortuga 2 (t2) ID: {id(t2)}")

print("\n--- 👣 Movimiento de Tortuga 1 ---")
t1.adelante() # Posición X: 1
t1.adelante() # Posición X: 2
t1.abajo()

print("\n--- 👣 Movimiento de Tortuga 2 ---")
# Hacemos que t2 se mueva una distancia diferente
t2.adelante() # Posición X: 1
t2.adelante() # Posición X: 2
t2.adelante() # Posición X: 3

print("\n--- 🔍 Verificación de Independencia ---")
# Demostramos que las posiciones no interfieren
print(f"Posición final de t1: {t1.obtener_posicion()}") # Debe ser 2
print(f"Posición final de t2: {t2.obtener_posicion()}") # Debe ser 3

# T1 reinicia, T2 no
print("\n--- 🔄 T1 Reinicia, T2 se queda ---")
t1.reiniciar()
t2.abajo() # Simplemente para imprimir su posición sin modificarla

print(f"Posición final de t1: {t1.obtener_posicion()}") # Debe ser 0
print(f"Posición final de t2: {t2.obtener_posicion()}") # Sigue siendo 3

print("--- ✅ Fin del Script ---")


        
 
