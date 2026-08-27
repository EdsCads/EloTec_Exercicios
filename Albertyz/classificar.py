# Receba a idade do usuário
# E classifique ele em até 12 (criança)dos 13 aos 17 (adolescente)acima (adulto)

idade = int(input("Digite sua idade:"))
if idade <= 12: # Se for menor que 12 será Criança
    print("Você é crianca!")
    
else:           # Seguindo o proximo codigo abaixo
                # Se a idade for menor ou iqual será adolescente
    if idade  <= 18:
        print("Você é adolescente!")
    else:       # Se não você será Adulto conforme o codigo acima
        print("Você é adulto")


if idade <=13:   # Se for menor que 13 será Criança
    print("Criança")

elif idade <=18: # Else e if (elif) ficam juntos com um codigo mas simples 
    print("Adolescente")
else:            # Se não você será Adulto
    print("Adulto")
    