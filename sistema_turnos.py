from pacientes import Paciente


class SistemaTurnos:
    def __init__(self):
        # Vector de pacientes
        self.__pacientes = []

        # Días y horarios de atención
        self.__dias = [
            "Lunes", "Martes", "Miércoles",
            "Jueves", "Viernes", "Sábado", "Domingo"
        ]

        self.__horarios = [
            "09:00", "10:00", "11:00",
            "14:00", "15:00", "16:00"
        ]

        # Matriz: 0 = Disponible, 1 = Ocupado
        self.__matriz = [
            [0 for dia in self.__dias]
            for hora in self.__horarios
        ]

    @property
    def dias(self):
        return self.__dias.copy()

    @property
    def horarios(self):
        return self.__horarios.copy()

    def registrar_turno(self, cedula, nombres, edad,
                        especialidad, dia, hora,
                        valor, prioritario):

        cedula = cedula.strip()
        nombres = nombres.strip()
        especialidad = especialidad.strip()

        # Validación de datos
        if len(cedula) != 10 or not cedula.isdigit():
            raise ValueError(
                "La cédula debe contener 10 dígitos."
            )

        if not nombres:
            raise ValueError("Ingrese los nombres del paciente.")

        # Conversión a número entero
        try:
            edad = int(edad)
        except ValueError:
            raise ValueError("La edad debe ser un número entero.")

        if not 0 <= edad <= 120:
            raise ValueError("Ingrese una edad válida.")

        if not especialidad:
            raise ValueError("Seleccione una especialidad.")

        if dia not in self.__dias:
            raise ValueError("Seleccione un día válido.")

        if hora not in self.__horarios:
            raise ValueError("Seleccione un horario válido.")

        # Conversión a número real
        try:
            valor = float(valor)
        except ValueError:
            raise ValueError("Ingrese un valor de consulta válido.")

        if not 0 <= valor < float("inf"):
            raise ValueError("El valor de consulta no es válido.")

        if prioritario not in ("Sí", "No"):
            raise ValueError("Seleccione el tipo de atención.")

        # Conversión a dato lógico
        prioritario = prioritario == "Sí"

        # Posiciones dentro de la matriz
        fila = self.__horarios.index(hora)
        columna = self.__dias.index(dia)

        if self.__matriz[fila][columna] == 1:
            raise ValueError(
                "Este turno ya está ocupado. Seleccione otro."
            )

        # Creación del objeto paciente
        paciente = Paciente(
            cedula, nombres, edad, especialidad,
            dia, hora, valor, prioritario
        )

        # Almacenar en el vector
        self.__pacientes.append(paciente)

        # Actualizar la matriz
        self.__matriz[fila][columna] = 1

    def visualizar_turnos(self):
        return [
            paciente.obtener_datos()
            for paciente in self.__pacientes
        ]

    def consultar_paciente(self, cedula):
        resultados = []

        for paciente in self.__pacientes:
            if paciente.cedula == cedula.strip():
                resultados.append(paciente.obtener_datos())

        return resultados

    def mostrar_reporte(self):
        return [fila.copy() for fila in self.__matriz]

    def obtener_resumen(self):
        total = len(self.__dias) * len(self.__horarios)
        ocupados = sum(sum(fila) for fila in self.__matriz)
        disponibles = total - ocupados

        return total, ocupados, disponibles
