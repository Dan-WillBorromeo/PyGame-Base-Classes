import pygame

class BaseSprite:
    # Base class for all game sprites with position and basic rendering.
    
    def __init__(self, width, height, x, y):
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, width, height)
    
    def updatePosition(self, x, y):
        # Update sprite position and rect.
        self.x = x
        self.y = y
        self.rect.topleft = (x, y)
    
    def containsPoint(self, x, y):
        # Check if a point is within sprite bounds.
        return self.rect.collidepoint(x, y)
    
    def draw(self, screen):
        # Override in subclasses to implement drawing.
        raise NotImplementedError("Subclasses must implement draw()")