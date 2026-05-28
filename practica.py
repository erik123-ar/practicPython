
print("=== SISTEMA DE ESTUDIANTES ===")

nombre = input("Ingrese el nombre del estudiante: ")
colegio = input("Ingrese el nombre del colegio: ")
edad = int(input("Ingrese la edad del estudiante: "))

if edad >= 18:
    estado = "Mayor de edad"
else:
    estado = "Menor de edad"

print("\n=== RESULTADO ===")
print("Estudiante:", nombre)
print("Colegio:", colegio)
print("Edad:", edad)
print("Estado:", estado)