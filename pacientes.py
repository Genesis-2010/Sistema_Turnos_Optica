
class Paciente:
    def __init__(self, cedula, nombres, edad, especialidad,
                 dia, hora, valor_consulta, prioritario):

        self.__cedula = cedula
        self.__nombres = nombres
        self.__edad = edad
        self.__especialidad = especialidad
        self.__dia = dia
        self.__hora = hora
        self.__valor_consulta = valor_consulta
        self.__prioritario = prioritario
        self.__codigo = "P" if prioritario else "N"

    @property
    def cedula(self):
        return self.__cedula

    @property
    def dia(self):
        return self.__dia

    @property
    def hora(self):
        return self.__hora

    def mostrar_datos(self):
        print(f"Cédula: {self.__cedula}")
        print(f"Nombres: {self.__nombres}")
        print(f"Edad: {self.__edad} años")
        print(f"Especialidad: {self.__especialidad}")
        print(f"Día: {self.__dia}")
        print(f"Hora: {self.__hora}")
        print(f"Valor de consulta: ${self.__valor_consulta:.2f}")
        print(f"Atención prioritaria: {'Sí' if self.__prioritario else 'No'}")
        print(f"Código de atención: {self.__codigo}")
        print("-" * 40)
        
    def obtener_datos(self):
        return (
            self.__cedula,
            self.__nombres,
            self.__edad,
            self.__especialidad,
            self.__dia,
            self.__hora,
            f"${self.__valor_consulta:.2f}",
            "Sí" if self.__prioritario else "No",
            self.__codigo
        )