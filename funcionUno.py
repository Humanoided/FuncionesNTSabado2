def crear_lista_estudiantes(numeroEstudiantes):
    estudiantes = []
    for i in range(numeroEstudiantes):
        estudiante = {}
        estudiante["id"] = input()
        
        estudiante["id"]=input("Digite el id: ")
        estudiante["nombres"]=input("Digite los nombres: ")
        estudiante["documento"]=input("Digite el documento: ")
        estudiante["semestre"]=input("Digita tu semestre: ")
        estudiantes.append(estudiante)
    return estudiantes  

crear_lista_estudiantes(5)