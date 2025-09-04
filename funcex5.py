def chave_valor (**Kwargs):
    x= Kwargs.get('nome')
    print(x)

chave_valor(nome="Lucas", idade=25, cidade="São Paulo", profissao="Desenvolvedor")