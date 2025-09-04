def criar_perfil_usuario(nome,idade,profissao=None, cidade=None, interesses=None):
    perfil= {

         "nome": nome,
         "idade": idade,
    }
    if profissao:
        perfil["profissao"] = profissao
    if cidade:
        perfil["cidade"] = cidade
    if interesses:
        perfil["interesses"] = interesses

    return perfil

perfil1 = criar_perfil_usuario("Lucas", 25, profissao="Desenvolvedor", cidade="São Paulo", interesses=["programação", "música"])
print(perfil1)

   
