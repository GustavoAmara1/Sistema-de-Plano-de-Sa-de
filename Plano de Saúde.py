print('Olá, Bem vindo a empresa: Sua saúde é meu plano de Gustavo Amaral') #boas vindas
print('\npara começar seu atendimento siga as instruções abaixo.')
while True: #fiz esse laço pra ele so funcionar com informações válidas
    idade = int(input('\nInforme aqui sua Idade -> : ')) #inicio do programa, onde o cliente vai informar sua idade

    if idade >= 0 and idade < 19:
        porcentagem = 100 / 100

    elif idade >= 19 and idade < 29:
        porcentagem = 150 / 100

    elif idade >= 29 and idade < 39:
        porcentagem = 225 / 100

    elif idade >= 39 and idade < 49:
        porcentagem = 240 / 100

    elif idade >= 49 and idade < 59:
        porcentagem = 350 / 100

    elif idade >= 59:
        porcentagem = 600 / 100

    else:
        print('Idade não valida!')
        continue
    valorbase = float(input('\nInforme aqui o valor base do Plano-> :R$ ')) #coloquei float para que possa abrangir mais os valores
    valormensal = valorbase * porcentagem
    print(f'Valor mensal do seu plano -> R$:{valormensal:.2f}')
    print('Obrigado pela preferencia!')
    break
