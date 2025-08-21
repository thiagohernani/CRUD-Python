class Users:
    def __init__(self, nome, telefone, email, id): # Define a ordem na hora de imprimir
        self.__nome = nome
        self.__email = email
        self.__telefone = telefone
        self.__id = id

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome
    
    def get_telefone(self):
        return self.__telefone
    
    def get_email(self):
        return self.__email
    
    def set_nome(self, nome):
        self.__nome = nome
    
    def set_email(self, email):
        self.__email = email

    def set_telefone(self, telefone):
        self.__telefone = telefone

    def to_String(self):
        return f"ID: {self.get_id()}| Nome: {self.get_nome()} |  Telefone: {self.get_telefone()} | E-mail: {self.get_email()}"
    

