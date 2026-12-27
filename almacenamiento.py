from typing import Protocol, runtime_checkable
import csv
import json
import copy
import os

@runtime_checkable
class Almacenable(Protocol):

    def guardar(self, resultado) -> None:
        ...

class AlmacenamientoMemoria:

    def __init__(self):
         self.__memoria = []

    def guardar(self, resultado) -> None:
        dato_memoria = copy.deepcopy(resultado)
        self.__memoria.append(dato_memoria)

    @property
    def datos(self) -> list:
         return copy.deepcopy(self.__memoria)

class AlmacenamientoCSV:

    def __init__(self,ruta:str):
        if not type(ruta) == str:
            raise TypeError("TIPO DE RUTA NO VALIDA")
        self.ruta:str = ruta

    def guardar(self, resultado) -> None:

        if isinstance(resultado, bool) or not isinstance(resultado, (dict, int, float)):
                raise TypeError("Formato de resultado no soportado")
        archivo_existe = os.path.exists(self.ruta) and os.path.getsize(self.ruta) > 0
        tipo = type(resultado).__name__
        resultado = json.dumps(resultado, ensure_ascii=False) if isinstance(resultado, dict) else resultado
        with open(self.ruta, mode="a", newline='', encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            if not archivo_existe:
                 escritor.writerow(["tipo","resultado"])
            escritor.writerow([tipo, resultado])
            

class AlmacenamientoJSON:
    def __init__(self,ruta:str):
        if not type(ruta) == str:
            raise TypeError("TIPO DE RUTA NO VALIDA")
        self.ruta:str = ruta

    def guardar(self, resultado) -> None:
        if isinstance(resultado, bool) or not isinstance(resultado, (dict, int, float)):
                        raise TypeError("Formato de resultado no soportado")
        datos = []
        if os.path.exists(self.ruta) and os.path.getsize(self.ruta) > 0:
            with open(self.ruta, mode="r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                if not isinstance(datos, list):
                    raise ValueError("El archivo JSON debe contener una lista en la raíz")

        datos.append(resultado)

        with open(self.ruta, mode="w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

