def calcular_imc(peso, altura):
    peso = float(peso)
    altura = float(altura)
    imc = peso / (altura ** 2)

    if imc < 18.5:
        print(f"Seu IMC é {imc:.2f} - Abaixo do peso")
    elif 18.5 <= imc <= 24.9:
        print(f"Seu IMC é {imc:.2f} - Peso normal")
    elif 25.0 <= imc <= 29.9:
        print(f"Seu IMC é {imc:.2f} - Sobrepeso")
    elif 30.0 <= imc <= 34.9:
        print(f"Seu IMC é {imc:.2f} - Obesidade grau 1")
    elif 35.0 <= imc <= 39.9:
        print(f"Seu IMC é {imc:.2f} - Obesidade grau 2")
    else:
        print(f"Seu IMC é {imc:.2f} - Obesidade grau 3")


# Entrada do usuário
while True:
    peso_usuario = input("Digite seu peso (kg): ")
    altura_usuario = input("Digite sua altura (m): ")

    # Validar entradas
    try:
        peso_usuario = float(peso_usuario)
        altura_usuario = float(altura_usuario)

        if peso_usuario <= 0 or altura_usuario <= 0:
            print('Ops, digite novamente.')
            continue
        break

    except ValueError:
        print('Digite apenas números!')

calcular_imc(peso_usuario, altura_usuario)
