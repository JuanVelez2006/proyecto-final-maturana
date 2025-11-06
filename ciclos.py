#num = 1 
#while num <=7:
    #print(num, end = "")
    #num += 1
    
    
#num = 23
#while num >=-7:
    #print(num, end = "")
    #num -= 6
    
    
#num = 10
#while num >=-0:
    #print(num)
    #num -= 1
    
    
#num = 11
#while num <= 34:
  #num += 1
  #if(num % 2 == 0):
    #print(num, end = "")
    

#num = 1 
#while num <= 49:
    #num =+1
    #if (num % 3 == 0):
        #print(num)
        
    
#num = 1
#while num <= 99:
  #num += 1
  #if(num % 3 == 0 and num % 4 == 0):
    #print(num)
    
#num = 1 
#while num <=99:
    #num += 1
    #if (num <50 and num <65):
        #print(num, end = "")
        
        #""""""
        
# ACUMULADORES 

#suma = 0 
#i = 1 
#while i <= 10:
    #suma = suma +i
    #i = i+1
    #print("suma =", suma)
    
# SALARIOS 

#usuario = 1 
#suma = 0 
#while usuario <= 10:
    #valor = int(input(f"usuario {usuario}"))
    #suma += valor
    #usuario += 1

#print(f"El promedio de los valores de los 10 usuarios es {suma / 10}")

#suma = 0
#i = 0 
#while i <= 10: 
    #suma +=i
    #i +=1
    
#print("La suma de todas las interacciones es:", suma)


#acumulador_salario = 0 

#promedio = 0
#cont = 1 
#while cont <= 10: 
    #salario = float (input("Ingrese Salario Mensual:"))
    #acumulador_salario += salario
    #cont += 1 
#print("El promedio del salario es:", acumulador_salario/10)    }

# EJERCICIOS EVALUATIVOS 1 AL 5

#1. Realice un programa que sume los números impares entre el 0 y el 30 e imprima el
#resultado de la suma.


suma = 0
contador = 0

while contador <= 30:
    if contador %2 !=0:
        suma += contador
    contador += 1
print("Los numeros impares son:", suma)

        

#2. Realice un programa que pida al usuario 10 números enteros (debe leerlos uno a
#uno), y luego muestre en pantalla la suma de todos los números ingresados por el
#usuario.


suma = 0
contador = 0

while contador <= 10:
    Numero = int(input(f"Ingrese el numero {contador} entero:"))
    suma += Numero
    contador += 1
print(f"El resultado es:{suma}")  
   


#3. Realice un programa que le pida al usuario 10 nombres, y cuente cuantas veces
#escribió el nombre “Juan” (valide para que cuente a Juan, sin importar los cambios
#tipográficos de mayúsculas o minúsculas).

contador = 1
acumulador = 0

while contador <= 10:
    nombre = input("ingrese su nombre:").upper()
    if nombre == "JUAN":
        acumulador +=1
        contador +=1
print("El nombre Juan fue digitado:",acumulador,"Veces")


#4. ¿Recuerdas el juego de apostar un dinero y que dados 3 números ganaba 3 veces lo
#apostado, una vez y media, o perdía todo? Te propongo un reto, que tal si tomamos
#ese juego, y lo organizamos para que el usuario al correrlo pueda jugar 5 veces y
#luego de esas 5 veces le mostremos con cuánto dinero terminó.

import random as r

dinero = int(input("Ingrese cantidad de dinero:"))
contador = 1
total = 0

while contador <= 5:
    
    num1 = r.randint(0,4)
    num2 = r.randint(0,4)   
    num3 = r.randint(0,4)

    print("Tus numeros son", num1, num2, num3)
    if num1 == num2 == num3:
        ganancia = dinero * 3
        print(f"Ganaste {ganancia}")
        total += ganancia
    
    elif num1 == num2 or num2 == num3 or num1 == num3:
            ganancia = int(dinero * 1.5)
            print(f"Ganaste, {ganancia}")
            total += ganancia
    
    else:
        print("no ganaste nada")
        total += dinero
        contador += 1
    
print(f"\nTerminaste con {total}")




#5. Realice un programa que lea N empleados de una fábrica, y a cada uno le pida,
#nombre, edad, salario, gastos mensuales.
#a. Muestre cuánto suma el salario resultante (salario – gastos mensuales) de
#todos empleados.
#b. Indique a cuántos empleados, sus gastos superan el salario.

# Programa que lee N empleados y calcula:
# - La suma del salario resultante (salario - gastos)
# - Cuántos empleados tienen gastos mayores al salario
# - Muestra el nombre y salario resultante de cada uno

total_resultante = 0
contador_gastos_mayores = 0

N = int(input("Ingrese la cantidad de empleados: "))
i = 1

print()  

while i <= N:
    print("Empleado", i)
    nombre = input("Ingrese el nombre: ")
    edad = int(input("Ingrese la edad: "))
    salario = float(input("Ingrese el salario: "))
    gastos = float(input("Ingrese los gastos mensuales: "))

    salario_resultante = salario - gastos
    total_resultante = total_resultante + salario_resultante

    print("El salario resultante de", nombre, "es:", salario_resultante)
    print()  

    if gastos > salario:
        contador_gastos_mayores = contador_gastos_mayores + 1

    i = i + 1  

print("La suma total de los salarios resultantes es:", total_resultante)
print("Cantidad de empleados con gastos mayores al salario:", contador_gastos_mayores)







    



    
    
     
