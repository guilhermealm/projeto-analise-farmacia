# Este arquivo guarda as regras de negócio da nossa farmácia.

# Faz de conta que esta lista é o nosso estoque de remédios na prateleira.
ESTOQUE_DE_REMEDIOS = [
    {"nome": "Dipirona", "preco": 8.50},
    {"nome": "Paracetamol", "preco": 5.75},
    {"nome": "Amoxicilina", "preco": 25.00},
]

# Criei uma função para procurar um remédio na lista do estoque.
def buscar_remedio(nome_do_remedio):
    # Sobre a velocidade (Big-O):
    # Isso aqui é O(n). É como procurar um livro numa estante.
    # No pior caso, se o livro for o último, eu tenho que olhar todos.
    # "n" é o número total de remédios na prateleira.

    # Vou olhar cada remédio na lista, um por um.
    for remedio in ESTOQUE_DE_REMEDIOS:
        # Se o nome do remédio que estou olhando for igual ao que eu procuro...
        if remedio["nome"] == nome_do_remedio:
            # ...eu o encontrei! E retorno ele.
            return remedio
    
    # Se eu olhei a lista inteira e não achei, retorno nada.
    return None


# Criei uma função para dar desconto para clientes do programa de fidelidade.
def calcular_preco_com_desconto(preco_original, cliente_eh_fiel):
    # Sobre a velocidade (Big-O):
    # Isso aqui é O(1). É super rápido, quase instantâneo.
    # Não importa o preço, é sempre uma conta só.

    # Se o cliente for fiel...
    if cliente_eh_fiel == True:
        # ...eu calculo o preço com 10% de desconto.
        preco_com_desconto = preco_original * 0.90
        return preco_com_desconto
    else:
        # ...senão, o preço é o mesmo.
        return preco_original