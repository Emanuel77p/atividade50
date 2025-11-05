# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.


nome = input("Digite o nome do aluno: ")

nota1 = float(input("Digite a primeira nota (0-10): "))
nota2 = float(input("Digite a segunda nota (0-10): "))
nota3 = float(input("Digite a terceira nota (0-10): "))

media = (nota1 + nota2 + nota3) / 3

if media >= 7.0:
    situacao = "Aprovado"
elif media >= 5.0:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"Nome: {nome} | Média: {media:.1f} | Situação: {situacao}")
