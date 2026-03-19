try:
    num = int(input("Digite um número inteiro: "))
except ValueError:
    print("Erro: você deve digitar um número inteiro.")
else:
    print(f"Você digitou o número {num}.")
finally:
    print("Programa finalizado.")