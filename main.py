# ============================================
# 10 EJERCICIOS CON BUCLES FOR Y WHILE EN PYTHON
# ============================================

# 1. Mostrar números del 1 hasta el número ingresado (while)
def ejercicio1():
    n = int(input("Ingrese un número entero positivo: "))
    if n <= 0:
        print("Debe ingresar un número positivo.")
        return
    i = 1
    while i <= n:
        print(i)
        i += 1

# 2. Imprimir números pares entre 1 y 20 (for)
def ejercicio2():
    print("Números pares del 1 al 20:")
    for i in range(2, 21, 2):
        print(i)

# 3. Contar dígitos de un número (while)
def ejercicio3():
    n = int(input("Ingrese un número entero positivo: "))
    if n < 0:
        n = abs(n)
    contador = 0
    while n > 0:
        n //= 10
        contador += 1
    print(f"El número tiene {contador} dígitos.")

# 4. Suma de números del 1 al 100 (for)
def ejercicio4():
    suma = 0
    for i in range(1, 101):
        suma += i
    print(f"La suma de los números del 1 al 100 es: {suma}")

# 5. Contador descendente (while)
def ejercicio5():
    n = int(input("Ingrese un número entero: "))
    while n >= 0:
        print(n)
        n -= 1

# 6. Tabla de multiplicar (for)
def ejercicio6():
    n = int(input("Ingrese un número para ver su tabla de multiplicar: "))
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

# 7. Números impares hasta n (while)
def ejercicio7():
    n = int(input("Ingrese un número entero positivo: "))
    if n <= 0:
        print("Debe ingresar un número positivo.")
        return
    i = 1
    while i <= n:
        print(i)
        i += 2

# 8. Serie de Fibonacci (for)
def ejercicio8():
    n = int(input("Ingrese cuántos términos de Fibonacci desea ver: "))
    a, b = 0, 1
    print("Serie de Fibonacci:")
    for _ in range(n):
        print(a)
        a, b = b, a + b

# 9. Factorial de un número (while)
def ejercicio9():
    n = int(input("Ingrese un número entero positivo: "))
    if n < 0:
        print("El factorial no está definido para números negativos.")
        return
    resultado = 1
    while n > 1:
        resultado *= n
        n -= 1
    print(f"El factorial es: {resultado}")

# 10. Solicitar contraseña hasta que sea correcta (while simulado do-while)
def ejercicio10():
    contraseña_correcta = "python123"
    while True:
        contraseña = input("Ingrese la contraseña: ")
        if contraseña == contraseña_correcta:
            print("Contraseña correcta. Acceso permitido.")
            break
        else:
            print("Contraseña incorrecta. Intente nuevamente.")

# ============================================
# MENÚ PRINCIPAL
# ============================================
def menu():
    while True:
        print("\n=== MENÚ DE EJERCICIOS CON BUCLES ===")
        for i in range(1, 11):
            print(f"{i}. Ejercicio {i}")
        print("0. Salir")

        opcion = input("Seleccione un ejercicio: ")
        if opcion == "0":
            print("¡Hasta luego!")
            break
        elif opcion.isdigit() and 1 <= int(opcion) <= 10:
            globals()[f"ejercicio{opcion}"]()
        else:
            print("Opción inválida.")

# Ejecutar el menú
if __name__ == "__main__":
    menu()
