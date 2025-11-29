import pygame, sys, os

class BaseGame:
    # Base game class with common functionality for all games.
    
    def __init__(self, width, height, title="Game", fps=60):
        pygame.init()
        pygame.mixer.init()
        
        self.width = width
        self.height = height
        self.fps = fps
        self.running = False
        
        pygame.display.set_caption(title)
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        
        # Optional components
        self.background = None
        self.customCursor = None
        self.cursorRect = None
    
    def loadBackground(self, imagePath):
        # Load a background image.
        self.background = pygame.image.load(self.resourcePath(imagePath)).convert_alpha()
    
    def loadCustomCursor(self, imagePath, size=(30, 30)):
        # Load a custom cursor image.
        self.customCursor = pygame.image.load(self.resourcePath(imagePath)).convert_alpha()
        self.customCursor = pygame.transform.scale(self.customCursor, size)
        self.cursorRect = self.customCursor.get_rect()
        pygame.mouse.set_visible(False)
    
    def loadMusic(self, musicPath, volume=0.5, loop=True):
        # Load and play background music.
        pygame.mixer.music.load(self.resourcePath(musicPath))
        pygame.mixer.music.set_volume(volume)
        if loop:
            pygame.mixer.music.play(-1)
        else:
            pygame.mixer.music.play()
    
    def resourcePath(self, relativePath):
        try:
            basePath = sys._MEIPASS
        except Exception:
            basePath = os.path.abspath(".")
        return os.path.join(basePath, relativePath)
    
    def handleEvents(self):
        # Handle basic pygame events. Returns list of events for custom handling.
        # only call in child functions, not here
        events = pygame.event.get()
        keys = pygame.key.get_pressed()
        
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            if keys[pygame.K_ESCAPE]:
                self.running = False
        
        return events
    
    def update(self):
        # Override this method to implement game logic.
        pass
    
    def draw(self):
        # Override this method to implement rendering.
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((0, 0, 0))
    
    def drawCursor(self):
        # Draw custom cursor if loaded.
        if self.customCursor:
            self.cursorRect.topleft = pygame.mouse.get_pos()
            self.screen.blit(self.customCursor, self.cursorRect)
    
    def run(self):
        # Main game loop.
        self.running = True
        
        while self.running:
            self.clock.tick(self.fps)
            self.update()
            self.draw()
            pygame.display.flip()
        
        self.cleanup()
    
    def cleanup(self):
        # Cleanup resources before exit. Override in child if needed
        if self.customCursor:
            pygame.mouse.set_visible(True)