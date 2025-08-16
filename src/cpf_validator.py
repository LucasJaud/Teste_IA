def cpf_validator(cpf) -> bool:
    """
    Valida um CPF.
    Retorna True se válido, False se inválido.
    """
    cpf = [int(c) for c in cpf if c.isdigit()]
    if len(cpf) != 11:
        return False
    if cpf == cpf[::-1]:
        return False

    for i in range(9, 11):
        soma = sum(cpf[num] * ((i+1) - num) for num in range(0, i))
        digito = (soma * 10) % 11
        if digito == 10:
            digito = 0
        if digito != cpf[i]:
            return False
    return True