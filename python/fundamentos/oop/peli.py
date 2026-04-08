# catalogo = [
#     {"id:pelicula": 1, 
#     "titulo":"Interestelar",
#     "director": "Crisopher Nolan",
#     "genero": "Ciencia Ficcion",
#     "anio": 2014,
#     "disponibilidad": true},
# ]

# pelicula_prestada= [ 
#     {"pelicula_id":1,
#     "usuario":"Juan"},
#     {"pelicula_id":2,
#     "usuario": "Carolina"}
# ] 


class CinetecaDigital:

    def __init__(self, nombre, ubicacion):
       self.nombre = nombre
       self.ubicacion = ubicacion
       # {id_pelicula: {"titulo": titulo, "director": director, "genero": genero, "anio": anio}}
       self.catalogo = [
    {"id:pelicula": 1, 
    "titulo":"Interestelar",
    "director": "Crisopher Nolan",
    "genero": "Ciencia Ficcion",
    "anio": 2014,
    "disponibilidad": True}
]
       # {id_pelicula: nombre_usuario}
       self.peliculas_prestadas =  [
    {"pelicula_id":1,
    "usuario":"Juan"},
    {"pelicula_id":2,
    "usuario": "Carolina"}
]

    def agregar_pelicula(self, id_pelicula, titulo, director, genero, anio):
       nueva_pelicula = {
        "id_pelicula" : id_pelicula,
        "titulo" : titulo,
        "director" : director,
        "genero" : genero,
        "anio" : anio,
        "disponibilidad" : True
        }
       self.catalogo.append(nueva_pelicula)
       return self

   





    def prestar_pelicula(self, id_pelicula, usuario):            #diccionario pequeño
        pelicula_prestada = {
            "id_pelicula" : id_pelicula,
            "usuario" : usuario} 
        # #si la pelicula se encuentra disponible la puedo prestar
        # for pelicula{"disponibilidad"] == true: 
        #     if pelicula["id_pelicula"] == id_pelicula:
        #         if pelicula.disponibilidad == true:
        #             #puedo prestar la pelicula
        #             pelicula["disponibilidad"] = false

        #             pelicula_prestada ={
        #                 "id_pelicula": id_pelicula,
        #                 "usuario": usuario
        #             }
        #         self.peliculas_prestadas.append(pelicula_prestada)
        #     else:
        #         print("La pelicula no está disponible")
        # print("El id ingresado no está en el catalogo")
        for pelicula in self.catalogo:
            if pelicula["id_pelicula"] == id_pelicula:
                if pelicula["disponibilidad"] == True:
                    pelicula["disponibilidad"] = False
                    self.peliculas_prestadas.append(pelicula_prestada)
                else:
                    print("La pelicula no está disponible")
        print("El id ingresado no está en el catalogo")



    def devolver_pelicula(self, id_pelicula):
        for pelicula in self.catalogo:
            if pelicula["id_pelicula"]==id_pelicula:
                pelicula["disponibilidad"]= True
                return self
        for pelicula in self.peliculas_prestadas:
            if pelicula["id_pelicula"]==id_pelicula:
                self.peliculas_prestadas.remove(pelicula)
                return self 

#--------------------------------------------------------------------------------

    def buscar_por_genero(self, genero):
        for pelicula in self.catalogo:
            if pelicula["genero"]==Ciencia_Ficcion:
                pelicula["genero"]=True
                return self 
            
        

                

      
#    def buscar_por_director(self, director):
       




#    def mostrar_catalogo_completo(self):
       

