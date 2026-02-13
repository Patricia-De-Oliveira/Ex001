maior_altura = 0
menor_altura = 0

soma_masculino = 0
quantidade_masculino = 0

quantidade_feminino = 0

for i in range(15):
    print(f"Pessoa: {i}")

    altura = float(input("Digite a altura: "))

    genero = str(input("Digite o genero (M/F): ")).strip().upper()

    if altura > maior_altura:
        maior_altura = altura

    if altura < menor_altura:
        menor_altura = altura

    if genero == "M":
        soma_masculino += altura
        quantidade_masculino += 1
    elif genero == "F":
        quantidade_feminino += altura
if quantidade_masculino > 0:
    media_masculino = soma_masculino / quantidade_masculino
else:
    media_masculino = 0

print("\nRESULTADO")
print("Maior altura: ", maior_altura)
print("Menor altura: ", menor_altura)
print("Media de altura:(masculino)", media_masculino)
print("Quantidade de pessoas(feminino)", quantidade_feminino)

