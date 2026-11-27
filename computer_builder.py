class Computer:  #класс компьютера
    def __init__(self):
        self.cpu = None  #центральный процессор
        self.ram = None  #оперативная память
        self.storage = None  #накопитель
        self.gpu = None  #видеокарта
        self.components = []  #комплектующие

    def __str__(self):
        return (f"Компьютер: (процессор={self.cpu}, ОЗУ={self.ram}, накопитель={self.storage}, "
                f"видеокарта={self.gpu}, комплектующие={self.components})")


class ComputerBuilder:  #строитель компьютера
    def __init__(self):
        self.computer = Computer()

    def build_cpu(self, cpu):
        self.computer.cpu = cpu
        return self

    def build_ram(self, ram):
        self.computer.ram = ram
        return self

    def build_storage(self, storage):
        self.computer.storage = storage
        return self

    def build_gpu(self, gpu):
        self.computer.gpu = gpu
        return self

    def build_components(self, components):
        self.computer.components.extend(components)
        return self

    def build(self):  #вернуть собранный компьютер
        return self.computer


computer = (ComputerBuilder()
            .build_cpu("Intel Core i5-12400F")
            .build_ram("16 ГБ DDR4")
            .build_storage("SSD 512 ГБ")
            .build_gpu("GeForce RTX 3060")
            .build_components(["Блок питания 600 Вт", "Корпус ATX"])
            .build()
            )
print(computer)
