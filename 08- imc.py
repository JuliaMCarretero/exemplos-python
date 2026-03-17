# 1. Pegar as informações (usamos float porque tem ponto/vírgula)
peso = float(input("Digite o peso: "))
altura = float(input("Digite a altura: "))

# 2. Fazer a conta (o símbolo * é vezes e / é dividir)
imc = peso / (altura * altura)

# 3. Mostrar o resultado da conta
print("Seu IMC é:", imc)

# 4. O "Guarda" do programa decide qual mensagem mostrar
if imc < 18.5:
    print("Abaixo do peso")

if imc >= 18.5 and imc < 25:
    print("Peso normal")

if imc >= 25 and imc < 30:
    print("Sobrepeso")

if imc >= 30:
    print("Obesidade")