import pygame
import particle
import random


particles = []
width = 1280
height = 720

for i in range(5):
	particles.append(particle.Particel(random.random()* width, random.random()*height, random.random() * 30 + 5))


pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
# print("finsihed initializing")
while running:
	# print("running")
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	screen.fill("black")

	for particle in particles:
		particle.update()
		particle.render(screen)

	pygame.display.flip()
	clock.tick(60)

pygame.quit()