class User:
    def __init__(self, id, jmeno, prijmeni, heslo, email, nickname, role: str = "uzivatel"):
        self.id = id
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.__heslo = heslo
        self.email = email
        self.nickname = nickname
        self.role = role
        self.__aktivni = True

    def over_heslo(self, zadane_heslo):
        return self.__heslo == zadane_heslo

    def cele_jmeno(self):
        return f"{self.jmeno} {self.prijmeni}"

    def je_admin(self):
        return self.role == "admin"

    def je_aktivni(self):
        return self.__aktivni

    def deaktivovat(self):
        self.__aktivni = False