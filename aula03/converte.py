import sys

# Constantes para facilitar a manutenção e a leitura do código por alunos
ABSOLUTE_ZERO_C = -273.15
VALID_UNITS = {'C', 'F', 'K'}

def to_celsius(value: float, unit: str) -> float:
    """Converte qualquer unidade para Celsius."""
    if unit == 'C':
        return value
    elif unit == 'F':
        return (value - 32) * 5/9
    elif unit == 'K':
        return value + ABSOLUTE_ZERO_C
    else:
        # Levanta erro se a unidade não for reconhecida
        raise ValueError(f"Unidades válidas: {', '.join(sorted(VALID_UNITS))}")

def from_celsius(celsius: float, unit: str) -> float:
    """Converte de Celsius para a unidade desejada."""
    if unit == 'C':
        return celsius
    elif unit == 'F':
        return (celsius * 9/5) + 32
    elif unit == 'K':
        return celsius - ABSOLUTE_ZERO_C
    else:
        raise ValueError(f"Unidades válidas: {', '.join(sorted(VALID_UNITS))}")

def main():
    # Verifica se o número de argumentos está correto (script + 3 args)
    if len(sys.argv) != 4:
        print("Uso: python converte.py <valor> <unidade_origem> <unidade_destino>")
        sys.exit(1)

    try:
        # 1. Validação de conversão de tipo (garante que o valor é um número)
        valor_input = float(sys.argv[1])
        unidade_origem = sys.argv[2].upper()
        unidade_destino = sys.argv[3].upper()

        # 2. Validação de unidades (verifica se as unidades são C, F ou K)
        if unidade_origem not in VALID_UNITS or unidade_destino not in VALID_UNITS:
            raise ValueError(f"Unidade desconhecida. Unidades válidas: {', '.join(sorted(VALID_UNITS))}")

        # 3. Conversão para Celsius para validar o limite físico (Zero Absoluto)
        # Usamos o Celsius como unidade de referência para a validação física
        celsius_intermediario = to_celsius(valor_input, unidade_origem)

        if celsius_intermediario < ABSOLUTE_ZERO_C:
            raise ValueError(f"Temperatura abaixo de {ABSOLUTE_ZERO_C} C não é permitida.")

        # 4. Conversão final para a unidade de destino
        resultado = from_celsius(celsius_intermediario, unidade_destino)
        print(f"{resultado}")

    except ValueError as e:
        # Captura erros de valor (float inválido, unidade errada ou temperatura impossível)
        print(f"Erro de validação: {e}")
    except Exception as e:
        # Captura qualquer outro erro inesperado
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    main()
