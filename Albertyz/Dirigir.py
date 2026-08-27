# Verifica se a pessoa está apta para dirigir e se e pessoa tem cnh e idade o suficiente

dirigir = input("Você tem idade para dirigir (S/N)?")
cnh = input("Você tem CNH(S/N)?")

if (dirigir.upper() == "S") and (cnh.upper() == "N"):
    print("Permissao para dirigir concedida :)")

else: 
    print("Você não tem permissao para dirigir")

