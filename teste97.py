def fatorial(num = 1,show = False):
    """
    calcula o fatorial de um valor 
    param num = valor a ser calculado o fatorial
    param show = parametro opcional que caso True mostra a resolucao da conta
    return = retorna o valor do fatorial do número (num) ao fim da funcao 
    """
    from time import sleep

    f = 1
    for c in range(num,0 ,-1):
        if show:
            print(c,end ='',flush=True)
            if c > 1:
                print(f' x ',end='',flush=True)
            else:
                print(f' = ',end='',flush=True)
            sleep(0.5)
        f*= c
    return f


valor = int(input('fatorial de :'))


while True:
    mostrar = str(input('deseja saber a conta? [s/n]: ')).strip().lower() [:1]
    if mostrar not in ('s','n'):
        print('VALOR INVÁLIDO')
    else:
        m = mostrar == 's'
        break
print(fatorial(valor,m))
help(fatorial)