# valida String
def validate_string(text):
    """Valida as características de uma string e retorna um dicionário"""
    return{
        "type_string": type(text).__name__,
        "space": text.isspace(),
        "numeric": text.isnumeric(),
        "alphabetic": text.isalpha(),
        "alphanumeric": text.isalnum(),
        "uppercase": text.isupper(),
        "lowercase": text.islower()
    }

# Armazena entrada do usuário
something = input('Digite algo: ')
# Guarda return da função validate_string
answers = validate_string(something)

# Itera sobre o dicionário e mostra na tela a chave e valor
for k, v in answers.items():
    print(f"{k}: {v}")