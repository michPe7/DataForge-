
class Dataset:
    def __init__(self,nombre:str,datos:list[int|float]):
        self.nombre:str = nombre
        self.datos:list[int|float] = datos.copy()


    @property
    def datos(self) -> list[int|float]:
        return self.__datos.copy()

    @datos.setter
    def datos(self, datos:list[int|float]) -> None:
        for dato in datos:
            if type(dato) not in (int, float):
                raise TypeError("Datos no válidos")
        self.__datos = datos.copy()

    @property
    def cantidad(self) -> int:
        return len(self.__datos)

    def cambiar_datos(self, datos:list[int|float]) -> None:
        self.datos = datos

    def esta_vacio(self) -> bool:
        if not self.__datos:
            return True
        return False 



if __name__ == "__main__":
    datos = [1,67,9,4]
    dataset = Dataset("Prueba uno", datos)
    print(dataset.cantidad)
    data = dataset.datos
    data.append(50)
    print(data)
    print(dataset.datos)