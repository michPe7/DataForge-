from fuentes import FuenteDatos
from transformadores import Pipeline
from analizadores import Analizador
from almacenamiento import Almacenable
import copy
from datetime import datetime



class Resultado:
    def __init__(self,nombre:str, valor):
        if type(nombre) != str:
            raise TypeError("Nombre no valido")
        self.__nombre = nombre
        if type(valor) not in (int, float, dict):
            raise TypeError("Valor no valido")
        if isinstance(valor, dict):
            if not valor:
                raise ValueError("El diccionario no puede estar vacío")
            if any(type(v) not in (int, float) for v in valor.values()) or any(type(k) is not str for k in valor.keys()):
                raise ValueError("Todos los valores deben ser int o float y las claves str")
        self.__valor = copy.deepcopy(valor)
        self.__fecha = datetime.now()

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def valor(self) -> int|float|dict:
        return copy.deepcopy(self.__valor)

    @property
    def fecha(self) -> datetime:
        return self.__fecha


    
class Historial:

    def __init__(self):
        self.__historial = []

    def guardar(self,resultado):
        if not isinstance(resultado, Resultado):
            raise TypeError("Resultado no valido")
        self.__historial.append(copy.deepcopy(resultado))

    @property
    def cantidad(self) -> int:
        return len(self.__historial)

    @property
    def resultados(self) -> list[Resultado]:
        return copy.deepcopy(self.__historial)



class TrabajoDatos:

    def __init__(self, nombre:str,fuente_datos:FuenteDatos, pipeline:Pipeline,
                 analizador:Analizador,
                 almacenamiento):
        if not isinstance(nombre, str):
            raise TypeError("NOMBRE NO VALIDO")
        self.__nombre = nombre
        if not isinstance(fuente_datos, FuenteDatos):
            raise TypeError("FUENTE NO VALIDA")
        self.fuente_datos = fuente_datos
        if not isinstance(pipeline, Pipeline):
            raise TypeError("PIPLINE NO VALIDO")
        self.pipeline = pipeline
        if not isinstance(analizador, Analizador):
            raise TypeError("ANALIZADOR NO VALIDO")
        self.analizador = analizador
        if not isinstance(almacenamiento, Almacenable):
            raise TypeError("ALMACENAMIENTO NO VALIDO")
        self.almacenamiento = almacenamiento
        self.__historial = Historial()


    def etl(self) -> int|float|dict:
        dataset = self.fuente_datos.extraer()
        dataset_transformado = self.pipeline.transformar(dataset)
        analisis = self.analizador.analizar(dataset_transformado)
        self.almacenamiento.guardar(analisis)
        resultado = Resultado(self.__nombre, analisis)
        self.__historial.guardar(resultado)
        return analisis

    @property
    def historial(self):
        return copy.deepcopy(self.__historial)

    @property
    def nombre(self) -> str:
        return self.__nombre