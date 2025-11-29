import pygame, sys, os

class MenuButton:
    # A clickable menu button
    
    def __init__(self, x, y, width, height, text, font, 
                 bgColor=(0, 0, 0), textColor=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.bgColor = bgColor
        self.textColor = textColor
        self.label = font.render(text, True, textColor)
    
    def draw(self, screen):
        # Draw the button.
        pygame.draw.rect(screen, self.bgColor, self.rect)
        labelRect = self.label.get_rect(center=self.rect.center)
        screen.blit(self.label, labelRect)
    
    def isClicked(self, mousePos):
        # Check if button was clicked.
        return self.rect.collidepoint(mousePos)


class MenuScreen:
    # Base class for menu screens with buttons and background
    
    def __init__(self, width, height, title="Menu", backgroundPath=None):
        self.width = width
        self.height = height
        self.title = title
        self.running = False
        
        self.screen = pygame.display.get_surface()
        if not self.screen:
            self.screen = pygame.display.set_mode((width, height))
        
        # Load background
        if backgroundPath:
            self.background = pygame.image.load(self.resourcePath(backgroundPath)).convert_alpha()
        else:
            self.background = None
        
        # Fonts
        self.titleFont = pygame.font.Font(None, 36)
        self.buttonFont = pygame.font.Font(None, 36)
        self.textFont = pygame.font.Font(None, 28)
        
        self.buttons = []
        self.clock = pygame.time.Clock()
    
    def addButton(self, x, y, width, height, text, callback, 
                   bgColor=(0, 0, 0), textColor=(255, 255, 255)):
        # Add a button to the menu.
        button = MenuButton(x, y, width, height, text, self.buttonFont, 
                          bgColor, textColor)
        self.buttons.append((button, callback))
        return button
    
    def handleEvents(self):
        # Handle menu events.
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
                return False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mousePos = pygame.mouse.get_pos()
                for button, callback in self.buttons:
                    if button.isClicked(mousePos):
                        if callback:
                            callback()
        
        return True
    
    def draw(self):
        # Draw the menu.
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((255, 255, 255))
        
        for button, _ in self.buttons:
            button.draw(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        # Run the menu loop.
        self.running = True
        
        while self.running:
            self.clock.tick(60)
            if not self.handleEvents():
                break
            self.draw()

    def resourcePath(self, relativePath):
        try:
            basePath = sys._MEIPASS
        except Exception:
            basePath = os.path.abspath(".")
        return os.path.join(basePath, relativePath)

class PopupWindow:
    # A popup window for displaying text information.
    
    def __init__(self, screen, width, height, backgroundPath=None):
        self.screen = screen
        self.width = width
        self.height = height
        
        if backgroundPath:
            self.background = pygame.image.load(self.resourcePath(backgroundPath)).convert_alpha()
        else:
            self.background = pygame.Surface((width, height))
            self.background.fill((200, 200, 200))
        
        self.bgWidth, self.bgHeight = self.background.get_size()
        self.x = (screen.get_width() - self.bgWidth) // 2
        self.y = (screen.get_height() - self.bgHeight) // 2
        
        self.font = pygame.font.Font(None, 28)
    
    def show(self, text):
        # Display the popup with text.
        running = True
        lines = text.split("\n")
        lineHeight = self.font.get_height()
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
            
            self.screen.blit(self.background, (self.x, self.y))
            
            # Center text vertically
            totalHeight = len(lines) * lineHeight + (len(lines) - 1) * 5
            textY = self.y + (self.bgHeight - totalHeight) // 2
            
            for line in lines:
                rendered = self.font.render(line, True, (0, 0, 0))
                textX = self.x + (self.bgWidth - rendered.get_width()) // 2
                self.screen.blit(rendered, (textX, textY))
                textY += lineHeight + 5
            
            pygame.display.flip()
        
        return True
    
    def resourcePath(self, relativePath):
        try:
            basePath = sys._MEIPASS
        except Exception:
            basePath = os.path.abspath(".")
        return os.path.join(basePath, relativePath)