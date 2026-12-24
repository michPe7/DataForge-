
from abc import ABC, abstractmethod
from dataset import Dataset
import csv 
import json

class FuenteDatos(ABC):

    def __init__(self, nombre:str):
        self.nombre:str = nombre

    @abstractmethod
    def extraer(self)-> Dataset:
        ...


class FuenteCSV(FuenteDatos):
    def __init__(self, nombre:str, ruta:str):
        super().__init__(nombre)
        self.ruta_archivo:str = ruta

    def extraer(self) -> Dataset:
        data = []
        try:
            with open(self.ruta_archivo, mode="r", encoding="utf-8", newline="") as archivo:
                lector = csv.reader(archivo, delimiter=",", skipinitialspace=True)
                for dato in lector:
                    if len(dato) != 1:
                        raise ValueError("TIPO DE CSV INVALIDO")
                    try:
                        dato_num = int(dato[0].strip())
                        data.append(dato_num)
                    except ValueError:
                        try:
                            dato_num = float(dato[0].strip())
                            data.append(dato_num)
                        except ValueError:
                            raise ValueError("CSV con datos incorrectos")
                return Dataset(self.nombre,data)
        except FileNotFoundError:
            raise FileNotFoundError("EL ARCHIVO NO HA SIDO ENCONTRADO")

class FuenteJSON(FuenteDatos):
    def __init__(self, nombre, ruta:str):
        super().__init__(nombre)
        self.ruta:str = ruta


    def extraer(self) -> Dataset:
        data = []
        try:
            with open(self.ruta, mode = "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                if not isinstance(datos, list):
                    raise ValueError("JSON INVALIDO")
                for dato in datos:
                    if isinstance(dato, bool) or not isinstance(dato, (int, float)):
                        raise ValueError("DATOS DEL JSON NO NUMERICOS")
                    data.append(dato)
            return Dataset(self.nombre,data)

        except FileNotFoundError:
            raise FileNotFoundError("ARCHIVO NO ENCONTRADO")
        except json.JSONDecodeError:
            raise ValueError("JSON MAL FORMADO")

class FuenteMemoria(FuenteDatos):
    def __init__(self, nombre:str, datos:list):
        super().__init__(nombre)
        self.datos:list = datos.copy()

    def extraer(self) -> Dataset:
        if not isinstance(self.datos) != list:
            raise TypeError("DATOS NO VALIDOS")
        return Dataset(self.nombre, self.datos.copy())











if __name__ == "__main__":
    fuente = FuenteCSV("archivo", "tests/valido.csv")
    dataset = fuente.extraer()
    print(dataset.datos)