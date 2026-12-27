
from ejecuciones import TrabajoDatos

class DataForge:

    def __init__(self) -> None:
        self.__trabajos:list[TrabajoDatos] = []

    def agregar_trabajo(self, trabajo:TrabajoDatos) -> None:
        if not isinstance(trabajo, TrabajoDatos):
            raise TypeError("TIPO DE TRABAJO NO VALIDO")
        if any(trabajo.nombre == x.nombre for x in self.__trabajos):
            raise ValueError(f"Ya existe un trabajo con el nombre '{trabajo.nombre}'")
        self.__trabajos.append(trabajo)

    def consultar_trabajos(self) -> list[TrabajoDatos]:
        return self.__trabajos.copy()

    def cantidad_trabajos(self) -> int:
        return len(self.__trabajos)

    def consultar_trabajo(self, nombre:str) -> TrabajoDatos:
        for trabajo in self.__trabajos:
            if trabajo.nombre == nombre:
                return trabajo
        raise KeyError(f"No existe un trabajo con el nombre: {nombre}")

    def ejecutar_trabajo(self, nombre:str) -> int|float|dict:
        trabajo = self.consultar_trabajo(nombre)
        resultado = trabajo.etl()
        return resultado