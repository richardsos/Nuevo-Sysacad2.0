from flask import request
from services import AlumnoService
from mapping import AlumnoMapping

class AlumnoDTO:

    @staticmethod
    def obtener_datos_alumno():
        data = request.get_json()
        schema = AlumnoMapping()
        alumno_data = schema.load(data)
        return alumno_data


