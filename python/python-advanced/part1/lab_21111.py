#  File name: lab_21111.py
#  Description: Solution for the 'Python core syntax LAB #02' from Python Advanced: OOP
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-16
#  Version: 1.0
#  License: Apache
#

from lab_21110 import TimeInterval

class ExtendedTimeInterval(TimeInterval):
    """
    Estende TimeInterval para suportar adição e subtração com inteiros (segundos).

    Aplica o Princípio Aberto/Fechado (OCP - Open/Closed Principle) do SOLID:
    a classe base TimeInterval permanece fechada para modificações, enquanto seu
    comportamento é estendido por meio de herança sem alterar o código original.
    """
    def __add__(self, other):
        if isinstance(other, int) and not isinstance(other, bool):
            return self._from_seconds(self._to_seconds() + other)
        return super().__add__(other)

    def __sub__(self, other):
        if isinstance(other, int) and not isinstance(other, bool):
            return self._from_seconds(self._to_seconds() - other)
        return super().__sub__(other)

if __name__ == "__main__":
    # --- Testes do Lab ---
    fti = ExtendedTimeInterval(hours=21, minutes=58, seconds=50)
    sti = ExtendedTimeInterval(hours=1, minutes=45, seconds=22)

    assert str(fti + sti) == "23:44:12"
    assert str(fti - sti) == "20:13:28"
    assert str(fti * 2) == "43:57:40"
    assert str(fti + 62) == "21:59:52"
    assert str(fti - 62) == "21:57:48"
    assert str((fti + 62) + 10) == "22:00:02"
    
    print("Todos os testes passaram com sucesso!")
    print("fti + sti =", fti + sti)
    print("fti - sti =", fti - sti)
    print("fti * 2 =", fti * 2)
    print("fti + 62 =", fti + 62)
    print("fti - 62 =", fti - 62)
    print("(fti + 62) + 10 =", (fti + 62) + 10)
    

