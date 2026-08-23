###Encabezado de script
numero_global = 8
arreglo_numero = [0]*numero_global
##[0], [0], [0], [0], [0], [0], [0], [0]

##Funcion secundarias
def sumatoria(numero_local):
    resultado_sumatoria = 0
    resultado_sumatoria_2 = 0
    for i in range(numero_local):
        arreglo_numero[i] = int(input("Ingrese el valor de la posicion del arreglo: \n"))
        resultado_sumatoria = resultado_sumatoria + arreglo_numero[i]
        resultado_sumatoria_2 += arreglo_numero[1]

    return resultado_sumatoria

##Funcion principal
def main ():
    resultado_main = 0
    resultado_main_2 = 0
    print("Actividad 03 - Sumatoria acumulativa - Espacio de memoria estatico \n")
    resultado_main = sumatoria(numero_global)
    print("E resultado de la sumatoria es igual : ", resultado_main)
    
if __name__=="__main__":
    main()