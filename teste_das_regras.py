# Eu (o leigo) escrevendo:
# Este arquivo testa se as regras que eu criei em 'regras_da_farmacia.py' estão funcionando.
# Eu importo as funções que eu quero testar.
from regras_da_farmacia import buscar_remedio, calcular_preco_com_desconto

# --- TESTES PARA A FUNÇÃO DE BUSCAR REMÉDIO ---

def test_se_a_busca_acha_um_remedio_que_existe():
    # 1. Preparar: O que eu preciso para o teste? O nome de um remédio que eu sei que está no estoque.
    nome_para_buscar = "Paracetamol"
    
    # 2. Agir: Eu chamo a função que quero testar.
    resultado = buscar_remedio(nome_para_buscar)
    
    # 3. Verificar: O resultado foi o que eu esperava?
    # Eu espero que o resultado não seja nulo (ou seja, que ele tenha encontrado algo).
    assert resultado is not None
    # E eu espero que o nome do remédio encontrado seja "Paracetamol".
    assert resultado["nome"] == "Paracetamol"

def test_se_a_busca_nao_acha_remedio_que_nao_existe():
    # 1. Preparar: O nome de um remédio que eu sei que NÃO está no estoque.
    nome_para_buscar = "Aspirina"

    # 2. Agir e Verificar (tudo junto): Eu testo se a função retorna 'None' (nada), como esperado.
    assert buscar_remedio(nome_para_buscar) is None

# --- TESTES PARA A FUNÇÃO DE DESCONTO ---

def test_se_o_desconto_funciona_para_cliente_fiel():
    # 1. Preparar: Um preço e um cliente que É fiel.
    preco = 100.0
    cliente_fiel = True
    
    # 2. Agir: Chamo a função de calcular.
    preco_final = calcular_preco_com_desconto(preco, cliente_fiel)

    # 3. Verificar: Eu espero que o preço final seja 90.0 (100 com 10% de desconto).
    assert preco_final == 90.0

def test_se_nao_da_desconto_para_cliente_normal():
    # 1. Preparar: Um preço e um cliente que NÃO é fiel.
    preco = 100.0
    cliente_normal = False

    # 2. Agir: Chamo a função de calcular.
    preco_final = calcular_preco_com_desconto(preco, cliente_normal)
    
    # 3. Verificar: Eu espero que o preço final seja o mesmo, 100.0.
    assert preco_final == 100.0