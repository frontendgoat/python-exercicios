def voto(idade):
    from datetime import date
    idd = date.today().year - idade
    if idd < 16:
        return f'com{idd} anos é proibido votar'
    elif idd >=16 and idd < 18 or idd >65:
        return f'com {idd} anos é opcional votar'
    else:
        return f'com {idd} anos é obrigatorio votar'
    


nasc = int(input('data de nascimento: '))
print(voto(nasc))