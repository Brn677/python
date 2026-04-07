
def idade(num, nome):
    if num < 18:
        print(f'{nome} você é menor de idade {num}')
    else:
        print(f'{nome} você é maior de idade {num}')
    

idade(int(input('Digite sua idade: ')), input('Digite seu nome: '))


