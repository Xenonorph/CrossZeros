#!/usr/bin/env python
# coding: utf-8

# In[1]:


#krestiki-noliki
field = [['-'] * 4 for _ in range(4)]
field[0] = [' ',1,2,3]
field[1][0] = 1
field[2][0] = 2
field[3][0] = 3

dict = {1: 'X', 2: 'O'}

def check_winner(field):
    win = [(field[1][1],field[2][1],field[3][1]),
            (field[1][2],field[2][2],field[3][2]),
            (field[1][3],field[2][3],field[3][3]),
            (field[1][1],field[1][2],field[1][3]),
            (field[2][1],field[2][2],field[2][3]),
            (field[3][1],field[3][2],field[3][3]),
            (field[1][1],field[2][2],field[3][3]),
            (field[1][3],field[2][2],field[3][1])] 
    evens = [all(val == dict[player] for val in w) for w in win]
    return any(evens)

def print_field(field):
    for row in field:
       print(' '.join(map(str, row)))
    
player = 1
step = 0

print_field(field)

while step < 9:
    
    print(f'\nХод игрока {player}({dict[player]})')
    r = int(input('Введите номер строки: '))
    c = int(input('Введите номер столбца: '))
    if field[r][c] == 'X' or field[r][c] == 'O':
        print(f'Поле {r},{c} занято, переход хода к другому игроку\n')
    else:
        field[r][c] = dict[player]
        if check_winner(field):
            for row in field:
               print(' '.join(map(str, row)))
            print(f'\nИгра закончена!!! Победа игрока {player}({dict[player]})!!!')
            break
        step += 1
    player = (step % 2) + 1
    print_field(field)
    
if step == 9 and check_winner(field) == False:
    print(f'\nИгра закончена!!! Ничья!!!')

