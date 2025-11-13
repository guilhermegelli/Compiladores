import re

# ------------------------------
# 1. Analisador Léxico
# ------------------------------
def analisar_lexico(expressao):
    # Expressões regulares para tokens lógicos
    tokens = re.findall(r'\d+|AND|OR|NOT|\(|\)', expressao)
    print("\n=== ANÁLISE LÉXICA ===")
    for i, token in enumerate(tokens):
        tipo = "Número" if token.isdigit() else "Operador Lógico" if token in ["AND", "OR", "NOT"] else "Parêntese"
        print(f"[{i}] '{token}' → Tipo: {tipo}")
    return tokens

# ------------------------------
# 2. Analisador Sintático e Interpretador CORRIGIDO
# ------------------------------
def avaliar_expressao(tokens):
    # String final para ser avaliada pelo eval
    expressao_python = []

    for token in tokens:
        # 1. Substitui AND, OR, NOT pelos operadores Python minúsculos e booleandos
        if token == "AND":
            expressao_python.append(" and ")
        elif token == "OR":
            expressao_python.append(" or ")
        elif token == "NOT":
            expressao_python.append(" not ")
        # 2. Converte 0 e 1 para True e False
        elif token == "1":
            expressao_python.append("True")
        elif token == "0":
            expressao_python.append("False")
        # 3. Mantém parênteses
        elif token in ("(", ")"):
            expressao_python.append(token)
        else:
            print(f"Erro: Token inesperado '{token}'")
            return None
    
    # Junta os tokens convertidos em uma única string
    expressao_str = "".join(expressao_python)
    print(f"Expressão convertida para Python: '{expressao_str.strip()}'")

    try:
        # Avalia a expressão com os operadores e valores Booleanos do Python
        resultado = eval(expressao_str)
        # Converte o resultado booleano (True/False) de volta para int (1/0)
        return int(resultado)
    except Exception as e:
        print("Erro de sintaxe/avaliação na expressão:", e)
        return None

# ------------------------------
# 3. Função principal
# ------------------------------
def main():
    print("=== MINI COMPILADOR DE EXPRESSÕES LÓGICAS ===")
    expressao = input("Digite uma expressão lógica (ex: 1 AND 0 OR NOT 1): ")

    # Etapa 1: Análise Léxica
    tokens = analisar_lexico(expressao)

    # Etapa 2: Avaliação
    print("\n=== INTERPRETAÇÃO ===")
    resultado = avaliar_expressao(tokens)
    if resultado is not None:
        print(f"Resultado da expressão: {resultado}")

if __name__ == "__main__":
    main()