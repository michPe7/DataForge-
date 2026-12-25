from abc import ABC, abstractmethod
from dataset import Dataset

class Transformador(ABC):

    @abstractmethod
    def transformar(self, dataset:Dataset) -> Dataset:
        ...

class FiltroPositivo(Transformador):

    def transformar(self, dataset:Dataset) -> Dataset:
        datos_filtrados = []
        for dato in dataset.datos:
            if not dato <= 0:
                datos_filtrados.append(dato)
        return Dataset("Datos Filtrados Positivos", datos_filtrados)


class Escalador(Transformador):

    def __init__(self, factor:int|float):
        if not isinstance(factor, (int, float)) or isinstance(factor, bool):
            raise TypeError("FACTOR NO VALIDO")
        self.factor = factor

    def transformar(self, dataset:Dataset) -> Dataset:
        datos_escalados = [dato * self.factor for dato in dataset.datos]
        return Dataset(dataset.nombre, datos_escalados)

class Normalizador(Transformador):

    def transformar(self, dataset:Dataset) -> Dataset:
        if not dataset.datos:
            raise ValueError("DATASET VACIO")

        maximo = max(dataset.datos)
        minimo = min(dataset.datos)
        if maximo == minimo:
            return Dataset(dataset.nombre,[0.0 for dato in dataset.datos])
        diferencia =  maximo - minimo
        data_normalizada = []
        for dato in dataset.datos:
            dato -= minimo
            dato = dato / diferencia
            data_normalizada.append(dato)

        return Dataset(dataset.nombre,data_normalizada)

class Pipeline:

    def __init__(self, *transformadores: Transformador):
        for transformador in transformadores:
            if not isinstance(transformador, Transformador):
                raise TypeError("TRANFORMADOR NO VALIDO")
        self.transformadores:list[Transformador] = list(transformadores)

    def agregar(self, transformador:Transformador) -> None:
        if not isinstance(transformador, Transformador):
            raise TypeError("TRANSFORMADOR NO VALIDO")
        self.transformadores.append(transformador)

    def transformar(self, dataset:Dataset) -> Dataset:
        if not self.transformadores:
            raise ValueError("NO HAY TRANSFORMADORES EN EL PIPLINE")
        resultado = dataset
        for transformador in self.transformadores:
            resultado = transformador.transformar(resultado)
        return resultado


x = Normalizador()
data = Dataset("sepere",[5, 5, 5])
print(x.transformar(data).datos)
print(data.datos)