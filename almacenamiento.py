from typing import Protocol
import csv
import json
import copy
import os


class Alamacenable(Protocol):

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
        with open(self.ruta, mode="a", newline='', encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            if archivo_existe:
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
        with open(self.ruta+"/datos.csv", mode="a", encoding="utf-8") as archivo:
            json.dump(resultado,archivo,indent=4, ensure_ascii=False)

