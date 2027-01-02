#  File name: lab_21110.py
#  Description: Solution for the 'Python core syntax LAB #01' from Python Advanced: OOP
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-16
#  Version: 1.0
#  License: Apache
#


class TimeInterval:
    def __init__(self, *, hours=0, minutes=0, seconds=0):
        if not all(isinstance(arg, int) and not isinstance(arg, bool) for arg in (hours, minutes, seconds)):
            raise TypeError("Os parâmetros hours, minutes e seconds devem ser inteiros.")
        
        if hours < 0 or minutes < 0 or minutes >= 60 or seconds < 0 or seconds >= 60:
            raise ValueError("Valores inválidos para horas, minutos ou segundos.")

        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def _to_seconds(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds

    def _from_seconds(self, total_seconds):
        if total_seconds < 0:
            raise ValueError("O intervalo de tempo resultante não pode ser negativo.")
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        return type(self)(hours=hours, minutes=minutes, seconds=seconds)

    def __add__(self, other):
        if not isinstance(other, TimeInterval):
            raise TypeError("O tipo do objeto para a adição não é suportado")
        return self._from_seconds(self._to_seconds() + other._to_seconds())

    def __sub__(self, other):
        if not isinstance(other, TimeInterval):
            raise TypeError("O tipo do objeto para a subtração não é suportado")
        return self._from_seconds(self._to_seconds() - other._to_seconds())

    def __mul__(self, other):
        if not isinstance(other, int) or isinstance(other, bool):
            raise TypeError("O tipo do objeto para a multiplicação não é suportado")
        return self._from_seconds(self._to_seconds() * other)

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

if __name__ == "__main__":
    # --- Testes do Lab ---
    fti = TimeInterval(hours=21, minutes=58, seconds=50)
    sti = TimeInterval(hours=1, minutes=45, seconds=22)
    
    assert str(fti + sti) == "23:44:12"
    assert str(fti - sti) == "20:13:28"
    assert str(fti * 2) == "43:57:40"
    
    print("Todos os testes passaram com sucesso!")
    print("fti + sti =", fti + sti)
    print("fti - sti =", fti - sti)
    print("fti * 2   =", fti * 2)
