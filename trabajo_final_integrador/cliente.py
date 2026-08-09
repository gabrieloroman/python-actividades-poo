class Cliente:

    # Consigna 2:
    def __init__(self, numeroId, nombres, apellidos, email):
        self.__numeroId = numeroId
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__email = email

    def establecerNumeroId(self, numeroId):
        self.__numeroId = numeroId

    def establecerNombres(self, nombres):
        self.__nombres = nombres

    def establecerApellidos(self, apellidos):
        self.__apellidos = apellidos

    def establecerEmail(self, email):
        self.__email = email

    def obtenerNumeroId(self):
        return self.__numeroId

    def obtenerNombres(self):
        return self.__nombres

    def obtenerApellidos(self):
        return self.__apellidos

    def obtenerEmail(self):
        return self.__email
    
    # Consigna 5:
    def __eq__(self, otro):
        if isinstance(otro, Cliente):
            return self.__numeroId == otro.__numeroId
        return False

    def __str__(self):
        return (
            f"\n  Cliente (ID: {self.__numeroId})\n"
            f"  - Nombres: {self.__nombres}\n"
            f"  - Apellidos: {self.__apellidos}\n"
            f"  - Email: {self.__email}"
        ) 
