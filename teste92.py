def linha(txt):
    tam = len(txt) + 6
    print('='*tam)
    print(f'{txt:^{tam}}')
    print('='*tam)

escrita = str(input('deseja oque no titulo?: '))
linha(escrita)