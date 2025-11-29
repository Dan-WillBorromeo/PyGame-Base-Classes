import pygame, os, sys
from BaseSprite import BaseSprite

class AnimatedSprite(BaseSprite):
    # Sprite with animation support using sprite sheets.
    
    def __init__(self, width, height, x, y):
        super().__init__(width, height, x, y)
        self.animations = {}
        self.currentAnimation = None
        self.currentFrame = 0
        self.frameSpeed = 0.5
        self.loopAnimation = True
    
    def loadSpritesheet(self, path, animationName, frameWidth=None, frameHeight=None):
        # Load and slice a sprite sheet into frames.
        sheet = pygame.image.load(self.resourcePath(path)).convert_alpha()
        frames = self.sliceSpritesheet(
            sheet, 
            frameWidth or self.width, 
            frameHeight or self.height
        )
        self.animations[animationName] = frames
        return frames
    
    def sliceSpritesheet(self, sheet, frameWidth, frameHeight):
        # Slice a sprite sheet into individual frames.
        sheetWidth, sheetHeight = sheet.get_size()
        frameCount = sheetWidth // frameWidth
        frames = []
        for i in range(frameCount):
            frame = sheet.subsurface((i * frameWidth, 0, frameWidth, frameHeight))
            frames.append(frame)
        return frames
    
    def setAnimation(self, animationName, loop=True, resetFrame=True):
        # Set the current animation to play.
        if animationName not in self.animations:
            raise ValueError(f"Animation '{animationName}' not found")
        
        self.currentAnimation = animationName
        self.loopAnimation = loop
        if resetFrame:
            self.currentFrame = 0
    
    def updateAnimation(self):
        # Update animation frame (call this each game tick).
        if self.currentAnimation is None:
            return
        
        frames = self.animations[self.currentAnimation]
        self.currentFrame += self.frameSpeed
        
        if self.currentFrame >= len(frames):
            if self.loopAnimation:
                self.currentFrame = 0
            else:
                self.currentFrame = len(frames) - 1
    
    def getCurrentFrame(self):
        # Get the current frame image.
        if self.currentAnimation is None:
            return None
        
        frames = self.animations[self.currentAnimation]
        frameIndex = int(self.currentFrame)
        return frames[frameIndex] if frameIndex < len(frames) else frames[-1]
    
    def isAnimationFinished(self):
        # Check if current animation has finished playing.
        if self.currentAnimation is None or self.loopAnimation:
            return False
        
        frames = self.animations[self.currentAnimation]
        return int(self.currentFrame) >= len(frames) - 1
    
    def draw(self, screen):
        # Draw the current animation frame
        frame = self.getCurrentFrame()
        if frame:
            screen.blit(frame, (self.x, self.y))

    def resourcePath(self, relativePath):
        try:
            basePath = sys._MEIPASS
        except Exception:
            basePath = os.path.abspath(".")
        return os.path.join(basePath, relativePath)