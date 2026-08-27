



i = 0 # varuiavel para controle de fluxo
soma =0 # variável que guarda a soma 

while (i <5 ): # junto com a linha i +=1, faz o controle do fluxo, repitindo a pergunta ate chegar ao numero inserido na condição

    num = int(input("Digite seu número: ")) # pedirá o numero pro usuario
    soma = soma + num # para q o numero nao suma quando digitado em num, foi criado essa variavel  para guarda e somar os numeros



    i +=1

print("A soma dos números é igual a ", soma)