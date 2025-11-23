import random
import pygame
class button():
    def _init_(self,x,y, pos width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.pos = pos
def clicked(self, pos):
    self.pos = pygame.mouse.get__pos()
    if self.pos[0] > self.x and self.pos[0] < self.width:
        if self.poss[1] > self.y and self.pos[1] < self.y +self.height:
            return True
        return False
    class rpsgame():
        def _init_(self):
            pygame.init()
            self.screen = pygame.display.set_mode((960, 640))
            pygame.dislay.set_caption("Rps smasher")
            self.bg = pgame.image.load("background.jpeg")
            self.r_btn = pygame.image.load("rock1.png").convert_alpha()
            self.p_btn = pygame.image.load("paper2.png").convert_alpha()
            self.s_btn = pygame.image.load("scissor3.png").convert_alpha()self.choose_rock =
pygame.image.load("rock.png").convert_alpha()
self.choose_paper =
pygame.image.load("paper.png").convert_alpha()
self.choose_scissor =
pygame.image.load("scissor.png").convert_alpha()
self.screen.blit(self.bg, (0, 0))
self.screen.blit(self.r_btn, (20, 500))
self.screen.blit(self.p_btn, (330, 500))
self.screen.blit(self.s_btn, (640, 500))
self.rock_btn = Button(30, 520 (30, 520), 300, 140)
self.paper_btn = Button(340, 520 (340, 520), 300, 140)
self.scissor_btn = Button(640, 520 (640, 520), 300, 140)
self.font = pygame.font.font(('Splacth.ttf'), 90)
self.text = self.font.render(f" ", True, (255, 255, 255))
self.pl_score = 0
self.pc_score = 0
def player(self):
    if self.rock_btn,clicked(30):
self.p_option = "rock"
self.screen.blit(self.choose_rock, (120, 200))
elif self.paper_btn.clicked(340):
self.p_option = "paper"
self.screen.blit(self.choose_paper, (120, 200))
else:
self.scissor_btn.clicked(640):
self.p_option = "scissor"
self.screen.blit(self.choose_scissor, (120, 200))
return self.p_option
def computor(self):
    self.pc_random_choice = " "
    option = ["rock", "paper", "scissor"]
    pc_choice = random.choice(list(option))
    if pc_choice == "rock":
        self.pc_random_choice = "rock"
        pc_choice = self.choose_rock
    elif pc_choice == "rock":
        self.pc_random_choice = "paper"
        pc_choice = self.choose_paper
    else:
        self.pc_random_choice = "scissors"
        pc_choice = self.choose_scissors
        pc_option = self.screen.blit(pc_choice, (600, 200))return pc_option
    def pl_score_cache(self):
        self.pl_score = 0
        self.pc_score = 0
        def pl_score_cache(self):
            self.pl_score = 0
            self.pc_score = 0
            pl = self.p_option
            pc = self.pc_random_choice
            if pl == "rock" and pc == "paper" or pl == "paper" and pc =="scissors" or pl == "scissors" and pc == "rock":
                self.pc_score += 1
            elif pl == pc:
                pass
            else:
                self.pl_score += 1
                return self.pl_score
            def pc_score_cache(self):
                self.pl_score = 0
                self.pc_score = 0
                pl = self.p_option
                pc = self.pc_random_choice
                if pl == "rock" and pc == "paper" or pl == "paper" and pc == "scissors" or pl == "scissor" and pc == "rock":
                    self.pc_score += 1
                elif pl == pc:
                    pass
                else:
                    self.pl_score += 1
                    return self.pc_score
                def image_reset(self):
                    self.screen.blit(self.text, (330, 0))
                    self.text = self.font.render(" ", true, (0, 0, 0))
                    self.screen.blit(self.bg, (0, 0))
                    def game_loop(self):
                        run = True
                        clock = pygame.time.clock()
                        rps_game = rpsgame()
                        while run:
                            pygame.display.update()
                            self.screen.blit(self.text, (330, 0))
                            for event in pygame.event.get():
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if self.rock_btn.clicked(30) or self.paper_btn.clicked(340) or self.scissor_btn.clicked(640):
                                        rps_game.image_reset()
                                        rps_game.player()
                                        rps_game.computer()
                                        self.pl score += rps game.pl score cache()
                                        self.pc_score += rps_game.pc_score_cache()
                                        self.text = self.font.render(f"{self.pl_score:} {self.pc_score}", true, (255, 255, 255))
                                        pygame.display.flip()
                                        clock.tick(30)
                                    pygame.quit()
                            if__name__== '__main__':
                            game = rpsgame()
                            game.game_loop()            
