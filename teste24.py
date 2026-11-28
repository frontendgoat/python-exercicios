from datetime import date
ano = int(input('qual o ano que deseja analisar?'))
if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('o ano {} é bissexto'.format(ano))
else:
    print('ano {} nao é bissexto'.format(ano))
