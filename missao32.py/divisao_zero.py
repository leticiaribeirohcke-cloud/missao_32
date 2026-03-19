try:
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    resultado = n1 / n2
except ValueError:
    print("Erro: digite apenas números.")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")
else:
    print(f"Resultado: {resultado}")
finally:
    print("Fim do programa.")