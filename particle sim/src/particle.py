import pygame
import random
class Particel:
	def __init__(self, x, y, radius):
		self.x = x
		self.y = y
		self.radius = radius

		self.vx = (random.random() - 0.5) * 5
		self.vy = (random.random() - 0.5) * 5
		pass

	def update(self):
		if (self.x + self.radius > 1280): 
			if self.vx > 0: self.vx*=-1
			
		if (self.x - self.radius < 0): 
			if self.vx < 0: self.vx*=-1

		if (self.y + self.radius > 720): 
			if self.vy > 0: self.vy*=-1

		if (self.y - self.radius < 0): 
			if self.vy < 0: self.vy*=-1

		self.x += self.vx
		self.y += self.vy


	def render(self, screen):
		pygame.draw.circle(screen, "white", (self.x, self.y), self.radius)
		return
