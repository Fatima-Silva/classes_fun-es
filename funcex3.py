def criar_relatório(titulo, autor, data, conteudo, formato="PDF", confidencial= False, version=1.0):
    return {
        "titulo": titulo,
        "autor": autor,
        "data": data,
        "conteudo": conteudo,
        "formato": formato,
        "confidencial": confidencial,
        "versao": version
    }
relatorio1 = criar_relatório(
    "Relatório de Vendas", 
    "João Silva", 
    "2023-10-01", 
    "Conteúdo do relatório de vendas.", 
    formato="PDF", 
    confidencial=True, 
    version=1.0
)
print(relatorio1)
    