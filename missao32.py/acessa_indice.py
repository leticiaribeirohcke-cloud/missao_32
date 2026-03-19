lista = []

try:
    for i in range(5):
        nome = input(f"Digite o {i+1}º nome: ")
        lista.append(nome)

    indice = int(input("Digite o índice para acessar (0 a 4): "))
    print(f"Nome encontrado: {lista[indice]}")

except ValueError:
    print("Erro: índice inválido.")
except IndexError:
    print("Erro: índice não existe.")
else:
    print("Acesso realizado com sucesso.")
finally:
    print("Programa encerrado.")