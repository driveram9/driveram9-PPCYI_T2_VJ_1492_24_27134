class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

class ListaEnlazadaDoble:
    def __init__(self):
        self.cabeza = None

    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo

    def eliminar(self, dato):
        if self.cabeza is None:
            print("La lista está vacía")
            return
        apuntador = self.cabeza
        while apuntador is not None and apuntador.dato != dato:
            apuntador = apuntador.siguiente
        if apuntador is None:
            print(f"El valor {dato} no se encontró en la lista.")
            return
        if apuntador.anterior is not None:
            apuntador.anterior.siguiente = apuntador.siguiente
        else:
            self.cabeza = apuntador.siguiente
        if apuntador.siguiente is not None:
            apuntador.siguiente.anterior = apuntador.anterior

    def mostrar_inverso(self):
        if self.cabeza is None:
            print("La lista está vacía")
            return
        apuntador = self.cabeza
        while apuntador.siguiente is not None:
            apuntador = apuntador.siguiente
        while apuntador is not None:
            print(apuntador.dato, end=" <-> ")
            apuntador = apuntador.anterior
        print("None")

    def insertar_posicion(self, dato, pos):
        nuevo = Nodo(dato)
        if pos == 0:
            self.insertar_inicio(dato)
            return
        apuntador = self.cabeza
        for _ in range(pos-1):
            if apuntador is None:
                print("Posición fuera de rango")
                return
            apuntador = apuntador.siguiente
        if apuntador is None:
            print("Posición fuera de rango")
            return
        nuevo.siguiente = apuntador.siguiente
        nuevo.anterior = apuntador
        if apuntador.siguiente is not None:
            apuntador.siguiente.anterior = nuevo
        apuntador.siguiente = nuevo

    def modificar_posicion(self, pos, nuevo_dato):
        apuntador = self.cabeza
        for _ in range(pos):
            if apuntador is None:
                print("Posición fuera de rango")
                return
            apuntador = apuntador.siguiente
        if apuntador is not None:
            apuntador.dato = nuevo_dato

    def ordenar_desc(self):
        datos = []
        apuntador = self.cabeza
        while apuntador:
            datos.append(apuntador.dato)
            apuntador = apuntador.siguiente
        datos.sort(reverse=True)
        self._reconstruir(datos)

    def ordenar_asc(self):
        datos = []
        apuntador = self.cabeza
        while apuntador:
            datos.append(apuntador.dato)
            apuntador = apuntador.siguiente
        datos.sort()
        self._reconstruir(datos)

    def _reconstruir(self, datos):
        self.cabeza = None
        for d in datos:
            self.insertar_final(d)

    def suma(self):
        total = 0
        apuntador = self.cabeza
        while apuntador:
            total += apuntador.dato
            apuntador = apuntador.siguiente
        return total

    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            return
        apuntador = self.cabeza
        while apuntador.siguiente:
            apuntador = apuntador.siguiente
        apuntador.siguiente = nuevo
        nuevo.anterior = apuntador

    def mostrar(self):
        if self.cabeza is None:
            print("La lista está vacía")
        else:
            apuntador = self.cabeza
            while apuntador is not None:
                print(apuntador.dato, end=" <-> ")
                apuntador = apuntador.siguiente
            print("None")

    def insertar_despues(self, dato, buscado):
        nuevo = Nodo(dato)
        apuntador = self.cabeza
        while apuntador is not None and apuntador.dato != buscado:
            apuntador = apuntador.siguiente
        if apuntador is None:
            print(f"El valor {buscado} no se encontró en la lista.")
            return
        nuevo.siguiente = apuntador.siguiente
        nuevo.anterior = apuntador
        if apuntador.siguiente is not None:
            apuntador.siguiente.anterior = nuevo
        apuntador.siguiente = nuevo

def menu():
    lista = ListaEnlazadaDoble()
    while True:
        print("\n--- MENÚ ---")
        print("1. Insertar al Inicio")
        print("2. Eliminar Nodo")
        print("3. Mostrar Inverso")
        print("4. Insertar en Posición")
        print("5. Modificar Posición")
        print("6. Ordenar de Mayor a Menor")
        print("7. Ordenar de Menor a Mayor")
        print("8. Suma de Todos los Nodos")
        print("9. Insertar al Final")
        print("10. Mostrar Normal")
        print("11. Insertar después de un elemento buscado")
        print("0. Salir")

        opcion = int(input("Seleccione una opción: "))

        if opcion == 0:
            break
        elif opcion == 1:
            dato = int(input("Ingrese el dato: "))
            lista.insertar_inicio(dato)
        elif opcion == 2:
            dato = int(input("Ingrese el dato a eliminar: "))
            lista.eliminar(dato)
        elif opcion == 3:
            lista.mostrar_inverso()
        elif opcion == 4:
            dato = int(input("Ingrese el dato: "))
            pos = int(input("Ingrese la posición: "))
            lista.insertar_posicion(dato, pos)
        elif opcion == 5:
            pos = int(input("Ingrese la posición: "))
            nuevo = int(input("Ingrese el nuevo dato: "))
            lista.modificar_posicion(pos, nuevo)
        elif opcion == 6:
            lista.ordenar_desc()
        elif opcion == 7:
            lista.ordenar_asc()
        elif opcion == 8:
            print("Suma:", lista.suma())
        elif opcion == 9:
            dato = int(input("Ingrese el dato: "))
            lista.insertar_final(dato)
        elif opcion == 10:
            lista.mostrar()
        elif opcion == 11:
            dato = int(input("Ingrese el dato a insertar: "))
            buscado = int(input("Ingrese el valor después del cual insertar: "))
            lista.insertar_despues(dato, buscado)
        else:
            print("Opción inválida")

if __name__ == "__main__":
    lista = ListaEnlazadaDoble()
    lista.insertar_final(10)
    lista.insertar_final(20)
    lista.insertar_final(30)
    lista.insertar_final(40)
    lista.insertar_final(50)
    lista.insertar_final(60)
    lista.insertar_final(70)
    lista.insertar_final(80)
    lista.insertar_final(90)
    lista.insertar_final(100)
    print("Lista inicial:")
    lista.mostrar()
menu()
