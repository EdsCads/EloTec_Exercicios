# Verifica se o Arlame da empresa de seguranca fort foi ativado 
# Verifica se o Arlame(sensor) foi ativado e se a porta foi aberta para ativar o alarme 

sensor = input("Sensor de movimento foi ativado (S/N)?")
porta = input("A Porta foi aberta (S/N)? ")

if (sensor.lower() == "s") or (porta.lower() == "s" ) :
    print("Sensor de seguranca ativado")
else:
    print("Sensor de seguranca interropido")


