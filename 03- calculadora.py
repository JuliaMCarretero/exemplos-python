número1 = float(input("Digite o primeiro número: "))

número2 = float(input("Digite o segundo número: "))

print("\nEscolha a operação:")

print("1 - Soma (+)")

print("2 - Subtração (-)")

print("3 - Multiplicação (*)")

print("4 - Divisão (/)")

opcao = input("\nDigite o número da operação (1/2/3/4): ")

if opcao == '1':

    resultado = número1 + número2

    print(f"Resultado: {número1} + {número2} = {resultado}")

elif opcao == '2':

    resultado = número1 - número2

    print(f"Resultado: {número1} - {número2} = {resultado}")

elif opcao == '3':

    resultado = número1 * número2

    print(f"Resultado: {número1} * {número2} = {resultado}")

elif opcao == '4':

    if número2 != 0:

        resultado = número1 / número2

        print(f"Resultado: {número1} / {número2} = {resultado}")

    else:

        print("Erro: Não é possível dividir por zero!")

else:

    print("Opção inválida.")