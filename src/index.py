import random

# Desafio de nível de herói 

# Entrada de dados do herói
NomeDoHeroi = input("Digite o nome do herói: ").strip()

# Gera XP aleatoriamente
xp = random.randint(0, 12000)

print(f"\nXP gerado aleatoriamente: {xp}")
       
# Estrutura de decisão para determinar o nível do herói
if xp <= 1000:
    nível = "Ferro"
elif xp <= 2000:
    nível = "Bronze"
elif xp <= 5000:
    nível = "Prata"
elif xp <= 7000:
    nível = "Ouro"
elif xp <= 8000:
    nível = "Platina"
elif xp <= 9000:
    nível = "Ascendente"
elif xp <= 10000:
    nível = "Imortal"
else:
    nível = "Radiante"    

# Saída de dados do herói
print("\n" + "="*50)
print(f"O herói {NomeDoHeroi} possui {xp} XP e está no nível {nível}")
print("="*50)