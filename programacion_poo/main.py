# ========================================
# Programa principal
# Sistema de Mascotas usando POO
# ========================================

from mascota import Mascota

# Crear objetos
mascota1 = Mascota("Toby", "Perro", 3)
mascota2 = Mascota("Tom", "Gato", 5)

# Mostrar información
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()