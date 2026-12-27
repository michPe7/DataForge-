from abc import ABC, abstractmethod
from dataset import Dataset

class Analizador(ABC):

    @abstractmethod
    def analizar(self, dataset:Dataset) -> int|float|dict[int|float]:
        ...

class Promedio(Analizador):

    def analizar(self, dataset) -> float:
        if not dataset.datos:
            raise ValueError("DATOS VACIOS")
        return sum(dataset.datos)/len(dataset.datos)

class Maximo(Analizador):
    def analizar(self, dataset) -> int:
        if not dataset.datos:
            raise ValueError("DATOS VACIOS")
        return max(dataset.datos)

class Estadisticas(Analizador):

    def analizar(self, dataset) -> dict:
        if not dataset.datos:
            raise ValueError("DATOS VACIOS")
        estadisticas = {}
        estadisticas["cantidad datos"] = len(dataset.datos)
        estadisticas["valor minimo"] = min(dataset.datos)
        estadisticas["valor maximo"] = max(dataset.datos)
        estadisticas["promedio"] = sum(dataset.datos)/len(dataset.datos)
        estadisticas["suma total"] = sum(dataset.datos)
        return estadisticas    


x = Dataset('xd', [10, 20, 30, 40])
p,m,e = Promedio(), Maximo(), Estadisticas()
print(p.analizar(x))
print(m.analizar(x))
print(e.analizar(x))