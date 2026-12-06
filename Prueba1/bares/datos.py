import json
from pathlib import Path

RUTA_DATOS = Path(__file__).parent / "bares.json"

with RUTA_DATOS.open(encoding="utf-8") as fichero:
    BARES=json.load(fichero)

def listar_bares() -> list[dict]:
    """Devuelve la lista completa de bares."""
    return BARES

def listar_barrios() -> list:
    lista_barrios=[]
    for bar in BARES:
        if bar["barrio"] not in lista_barrios:
            lista_barrios.append(bar["barrio"])
    return lista_barrios
            
            
def filtrar_bares(termino: str, barrio: str) -> list:
    if termino:
        bares=buscar_bares(termino)
        
    else:
        bares=listar_bares()
        
    if not barrio:
        return bares
    
    bares_barrio=[]
    for bar in bares:
        if bar["barrio"]==barrio:
            bares_barrio.append(bar)
    return bares_barrio
        
        


def obtener_bar(identificador: int) -> dict | None:
    """Devuelve el bar con ese identificador, o None si no existe."""
    for bar in BARES:
        if bar["id"] == identificador:
            return bar
    return None


def buscar_bares(termino: str) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

    La comparación ignora mayúsculas y minúsculas.
    """
    resultados = []
    for bar in BARES:
        if normalizar(termino) in normalizar(bar["nombre"]):
            resultados.append(bar)
        if normalizar(termino) in normalizar(bar["especialidad"]):
            resultados.append(bar)
    return resultados

def bares_por_barrio(barrio:str) -> list[dict]:
    bares_por_barrio=[]
    for bar in BARES:
        if bar["barrio"] == barrio:
          bares_por_barrio.append({"id": bar["id"], "nombre": bar["nombre"], "barrio": bar["barrio"],"especialidad": bar["especialidad"], "precio": bar["precio"]})
    return bares_por_barrio  

def normalizar (texto:str) -> str:
    # Uso str.maketrans() para crear una tabla de reemplazos que cambia las
    # vocales con tilde por vocales sin tilde. translate(TABLA) devuelve una
    # cadena nueva con esos cambios. Antes paso todo a minúsculas con casefold().
    TABLA = str.maketrans("áéíóúü", "aeiouu")
    convertido=texto.casefold().translate(TABLA)
    return convertido

def existe_bar(nombre:str) -> bool:
    bares=listar_bares()
    # Decisión: no distingo mayúsculas ni tildes, porque «casa felipe» y «Casa Felipe» son el mismo bar y si no se podría colar repetido escrito de otra forma.
    for bar in bares:
        if normalizar(nombre) == normalizar(bar["nombre"]):
            return True
    return False 
    
#Respuesta Ejercicio 3 - Datos en memoria. Si hacemos un append de un bar desde el shell no lo vemos en el  navegador porque runserver y shell son procesos distintos y cada uno carga su propia copia de BARES.