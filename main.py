from flask import Flask, jsonify, request
#Se importan las siguientes librerias para poder trabajar con caracteres unicode.
import json
from unidecode import unidecode
import random
from proximo_feriado import NextHoliday


app = Flask(__name__)
peliculas = [
    {'id': 1, 'titulo': 'Indiana Jones', 'genero': 'Acción'},
    {'id': 2, 'titulo': 'Star Wars', 'genero': 'Acción'},
    {'id': 3, 'titulo': 'Interstellar', 'genero': 'Ciencia ficción'},
    {'id': 4, 'titulo': 'Jurassic Park', 'genero': 'Aventura'},
    {'id': 5, 'titulo': 'The Avengers', 'genero': 'Acción'},
    {'id': 6, 'titulo': 'Back to the Future', 'genero': 'Ciencia ficción'},
    {'id': 7, 'titulo': 'The Lord of the Rings', 'genero': 'Fantasía'},
    {'id': 8, 'titulo': 'The Dark Knight', 'genero': 'Acción'},
    {'id': 9, 'titulo': 'Inception', 'genero': 'Ciencia ficción'},
    {'id': 10, 'titulo': 'The Shawshank Redemption', 'genero': 'Drama'},
    {'id': 11, 'titulo': 'Pulp Fiction', 'genero': 'Crimen'},
    {'id': 12, 'titulo': 'Fight Club', 'genero': 'Drama'}
]


def obtener_peliculas():
    # Lógica para obtener la lista completa de películas
    return json.dumps(peliculas, ensure_ascii=False, indent=4) + '\n'


def obtener_pelicula(id):
    # Lógica para buscar la película por su ID y devolver sus detalles
    for pelicula in peliculas:
        if pelicula["id"] == id:
            return json.dumps(pelicula, ensure_ascii=False) + "\n"
    return json.dumps({"mensaje": "Película no encontrada"}, ensure_ascii=False) + "\n"

def obtener_pelicula_genero(genero):
    # Lógica para busar el listado de películas de un género específico
    peliculas_del_genero = []
    for pelicula in peliculas:
        if pelicula["genero"].lower() == genero.lower():
            peliculas_del_genero.append(pelicula)
    if len(peliculas_del_genero) == 0:
        return json.dumps({'mensaje': 'Género no encontrado'}, ensure_ascii=False) + "\n"
    return json.dumps(peliculas_del_genero, ensure_ascii=False) + "\n"

def obtener_pelicula_random():
    # Lógica para obtener una película random
    return json.dumps(random.choice(peliculas), ensure_ascii=False) + "\n"

def obtener_pelicula__random_genero(genero):
    # Lógica para busar el listado de películas de un género específico
    peliculas_del_genero = []
    for pelicula in peliculas:
        if pelicula["genero"].lower() == genero.lower():
            peliculas_del_genero.append(pelicula)
    if len(peliculas_del_genero) == 0:
        return json.dumps({'mensaje': 'Género no encontrado'}, ensure_ascii=False) + "\n"
    return json.dumps(random.choice(peliculas_del_genero), ensure_ascii=False) + "\n"

def buscar_pelicula():
# Lógica que devuelve todas las peliculas que coincidan con search
    peliculas_encontradas = []
    palabra = request.args.get('titulo')
    palabra = palabra.encode('latin1').decode('utf-8').lower()
    for pelicula in peliculas:
        if palabra in pelicula['titulo'].lower():
            peliculas_encontradas.append(pelicula)
    if len(peliculas_encontradas) == 0:
        return json.dumps({'mensaje': 'No se encontraron películas'}, ensure_ascii=False) + "\n"
    return json.dumps(peliculas_encontradas, ensure_ascii=False, indent=4) + "\n"

def agregar_pelicula():
    #Lógica para agregar una pelicula a la lista
    nueva_pelicula = {
        'id': obtener_nuevo_id(),
        'titulo': request.json['titulo'],
        'genero': request.json['genero']
    }
    peliculas.append(nueva_pelicula)
    print(peliculas)
    return json.dumps(nueva_pelicula, ensure_ascii=False), 201


def buscar_feriados():
    tipo = request.args.get('tipo')  # Obtener el tipo de feriado desde la URL
    print (tipo)
    if tipo:
        feriado = NextHoliday()
        feriado_info = feriado.buscar_proximo_feriado_por_tipo(tipo)  # Pasar el tipo a la función
        if feriado_info:
            return json.dumps(feriado_info, ensure_ascii=False, indent=4), 200
        else:
            return jsonify({'mensaje': 'No se encontraron feriados de ese tipo'}), 404
    else:
        return jsonify({'mensaje': 'Tipo de feriado no proporcionado'}), 400


        


def buscar_feriado_pelicula():
    #Busca la proxima fecha feriado y recomienda una peli segun el genero para ese dia
    genero = request.args.get('genero')
    genero = genero.encode('latin1').decode('utf-8')
    peli_recomendada= []
    for peli in peliculas:
        if genero == peli['genero']:
            peli_recomendada.append(peli)
    if len(peli_recomendada) == 0:
            return json.dumps({'mensaje': 'Género no encontrado'}, ensure_ascii=False) + "\n"
    peli_feriado=random.choice(peli_recomendada)
    feriado = NextHoliday()
    feriado.fetch_holidays()
    holiday = feriado.holiday
    response = {
        'pelicula': peli_feriado,
        'holiday': holiday
    }
    return json.dumps(response, ensure_ascii=False, indent=4) + "\n"
    

def actualizar_pelicula(id):
    # Lógica para buscar la película por su ID y actualizar sus detalles
    for pelicula in peliculas:
        if pelicula["id"] == id:
            pelicula['titulo'] = request.json['titulo']
            pelicula['genero'] = request.json['genero']
            return json.dumps(pelicula, ensure_ascii=False) + "\n"
    return json.dumps({'mensaje': 'Película no encontrada'}, ensure_ascii=False) + "\n"


def eliminar_pelicula(id):
    # Lógica para buscar la película por su ID y eliminarla
    if id > len(peliculas) or id <= 0:
        return json.dumps({"mensaje": "Película no encontrada \n"}, ensure_ascii=False) + "\n"
    if id > 0:
        for pelicula in peliculas:
            if pelicula["id"]==id:
                peliculas.remove(pelicula)
        for pelicula in peliculas:
            if pelicula["id"]>id:
                pelicula["id"] = pelicula["id"]-1
        return json.dumps({'mensaje': 'Película eliminada correctamente'}, ensure_ascii=False) + "\n"


def obtener_nuevo_id():
    if len(peliculas) > 0:
        ultimo_id = peliculas[-1]['id']
        return ultimo_id + 1
    else:
        return 1


app.add_url_rule('/peliculas', 'obtener_peliculas',
                  obtener_peliculas, methods=['GET'])
app.add_url_rule('/peliculas/<int:id>', 'obtener_pelicula', 
                  obtener_pelicula, methods=['GET'])
app.add_url_rule('/peliculas/<string:genero>', 'obtener_pelicula_genero', 
                  obtener_pelicula_genero, methods=['GET'])
app.add_url_rule('/peliculas/random', 'obtener_pelicula_random', 
                  obtener_pelicula_random, methods=['GET'])
app.add_url_rule('/peliculas/<string:genero>/random', 'obtener_pelicula_random_genero', 
                  obtener_pelicula__random_genero, methods=['GET'])
app.add_url_rule('/peliculas/buscar', 'buscar_pelicula', 
                  buscar_pelicula, methods=['GET'])
app.add_url_rule('/peliculas', 'agregar_pelicula', 
                  agregar_pelicula, methods=['POST'])
app.add_url_rule('/peliculas/<int:id>', 'actualizar_pelicula', 
                  actualizar_pelicula, methods=['PUT'])
app.add_url_rule('/peliculas/<int:id>', 'eliminar_pelicula', 
                  eliminar_pelicula, methods=['DELETE'])
app.add_url_rule('/feriados', 'buscar_feriados', 
                 buscar_feriados, methods=['GET'])
app.add_url_rule('/peliculas/feriado', 'buscar_feriado_pelicula',
                  buscar_feriado_pelicula, methods=['GET'])


if __name__ == '__main__':
    app.run()
