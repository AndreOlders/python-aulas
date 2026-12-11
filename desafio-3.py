
# Mensagem de boas vindas
print("Seja bem-vindo ao formulario de entrevista!")

# perguntas do formulario
name = input("Qual e seu nome? ")
lastname = input("Qual e seu ultimo nome? ")
home = input("Qual cidade onde mora? ")
hobbie = input("Me diga algo que goste de fazer :) : ")
job = input("Me diga a sua area de interresse de trabalho: ")
skill = input("Me diga seu nivel de habilidade nesta area (iniciante/intermediario/avancado): ")
money = input("Me diga sua pretensao salarial: ")

# resumo da entrevista
print(f""" 
_____________________________________________________________________________________________
            
                                      RESUMO DA ENTREVISTA
_____________________________________________________________________________________________
NOME: {name} {lastname}
VOCE MORA EM: {home}
AREA DE INTERESSE E NIVEL DE SKILL: {job} e seu nivel de habilidade é {skill}
PRETENSAO SALARIAL E: {money}
VOCE GOSTA DE: {hobbie}
_____________________________________________________________________________________________

OBRIGADO PELAS INFORMACOES, QUE A SORTE ESTEJA SEMPRE AO SEU LADO :)
""")