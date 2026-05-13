import re
from typing import List
from models import Person


class PersonDAO:
    def save(self, p: Person) -> None:
        errors = self.isValidToInclude(p)
        if errors:
            raise ValueError(errors)

    def isValidToInclude(self, p: Person) -> List[str]:
        errors = []

        parts = p.name.strip().split()
        if len(parts) < 2:
            errors.append("Nome deve ser composto por ao menos 2 partes")
        elif not all(part.isalpha() for part in parts):
            errors.append("Nome deve ser composto apenas de letras")

        if p.age < 1 or p.age > 200:
            errors.append("Idade deve estar no intervalo [1, 200]")

        if not p.emails:
            errors.append("Person deve ter pelo menos um Email associado")
        else:
            for email in p.emails:
                if not re.match(r'^[^@\s]+@[^@.\s]+\.[^@.\s]+$', email.name):
                    errors.append(f"Email '{email.name}' nao esta no formato valido (_@_._)")

        return errors
