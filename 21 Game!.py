#21 Game!
import pygame
import random 


pygame.init()
monitor = (1000, 800)
tela = pygame.display.set_mode(monitor)
pygame.display.set_caption('21 Game!')


cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
objetivo = 21
random.shuffle(cards)

player1 = [cards.pop(), cards.pop()]
player2 = [cards.pop(), cards.pop()]

turn = 1

player1_pass = False
player2_pass = False

pluscard = pygame.Rect(100, 600, 200, 60)
passcard = pygame.Rect(350, 600, 200, 60)
fonte = pygame.font.SysFont(None, 40)

while player1 or player2 == True:
    tela.fill((0, 120, 0))

    pygame.draw.rect(tela, (200, 200, 150,), pluscard)
    pygame.draw.rect(tela, (180, 180, 250), passcard)
    pass_text = fonte.render('Passar', True, (0, 0, 0))
    tela.blit(pass_text, (passcard.x + 60, passcard.y + 10))


    if turn == 1:
        text = fonte.render('Jogador 1: Comprar carta', True, (0, 0, 0))
    else:
        text = fonte.render('Jogador 2: Comprar carta', True, (0, 0, 0))
    tela.blit(text, (pluscard.x + 10, pluscard.y + 10))

    if turn == 1:
        txt1 = fonte.render(f'Jogador 1: {player1} (Total: {sum(player1)})', True, (255,255,255))
        tela.blit(txt1, (100, 100))
    elif turn == 2:
        txt2 = fonte.render(f'Jogador 2: {player2} (Total: {sum(player2)})', True, (255,255,255))
        tela.blit(txt2, (100, 150))


    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            exit()

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if pluscard.collidepoint(evento.pos):
                if cards:
                    new_card = cards.pop()
                    if turn == 1:
                        player1.append(new_card)
                        print('jogador 1 comprou:', new_card)
                        turn == 2
                    else:
                        player2.append(new_card)
                        print('Jogador 2 ocmprou:', new_card)
                        turn == 1

                else:
                    print('Não há cartas disponíveis')

            elif passcard.collidepoint(evento.pos):
                 if turn == 1:
                      player1_pass == True
                      turn == 2
                 else:
                      player2_pass == True
                      turn == 1
                 
if player1_pass and player2_pass:
    print(f'O total de cartas do primeiro jogador é: {sum(player1)}')
    print(f'O total de cartas do segundo jogador é: {sum(player2)}')

total1 = sum(player1)
total2 = sum(player2)

dif1 = abs(objetivo - total1)
dif2 = abs(objetivo - total2)

if total1 > objetivo:
    player1 == -1
elif total2 > objetivo:
    player2 == -1

if player1 and player2 == -1:
    print('Ambos estouraram!')
elif dif1 == 0 and dif2 == 0:
    print('Ambos com 21!')
elif dif1 < dif2 or player2 == -1:
    print('Jogador 1 ganhou')
else:
    print('Jogador 2 ganhou!')



player1 == False
player2 == False
pygame.display.flip()

pygame.quit()