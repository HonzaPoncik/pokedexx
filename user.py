class user:
    def __init__(self,id,jmeno,email,nickname,role:str="uzivatel"):
        self.id = id
        self.jmeno = jmeno
        self.email = email
        self.nickname = nickname
        self.role = role
        self.__aktivni = True
def cele_jmeno(self):
   return f"{self.jmeno} {self.prijmeni}"
def je_admin(self):
    return self.role == "admin"
def je_aktivni(self):
    return self.__aktivni
def deaktivovat(self):
    self.__aktivni = False