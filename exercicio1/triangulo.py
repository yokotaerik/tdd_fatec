class Triangulo:
    INVALIDO = "INVALIDO"
    ESCALENO = "ESCALENO"
    ISOSCELES = "ISOSCELES"
    EQUILATERO = "EQUILATERO"

    def classificar(self, a: int, b: int, c: int) -> str:
        if a <= 0 or b <= 0 or c <= 0:
            return self.INVALIDO
        if a + b <= c or a + c <= b or b + c <= a:
            return self.INVALIDO
        if a == b == c:
            return self.EQUILATERO
        if a == b or b == c or a == c:
            return self.ISOSCELES
        return self.ESCALENO
