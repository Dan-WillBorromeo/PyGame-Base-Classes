from random import randint, random
from AnimatedSprite import AnimatedSprite
from StateMachine import StateMachine

class PopupSprite(AnimatedSprite):
    # Sprite that randomly appears and disappears after a set time.
    # Perfect for whack-a-mole style games.
    
    # State constants
    STATE_HIDDEN = "hidden"
    STATE_APPEARING = "appearing"
    STATE_VISIBLE = "visible"
    STATE_DISAPPEARING = "disappearing"
    
    def __init__(self, width, height, x, y, maxConcurrent=5):
        super().__init__(width, height, x, y)
        
        self.maxConcurrent = maxConcurrent
        self.stateMachine = StateMachine(self.STATE_HIDDEN)
        
        # Timing parameters
        self.stayDuration = 0
        self.popupTime = 0
        self.cooldownDuration = 3
        self.lastHiddenTime = -self.cooldownDuration
        self.minStay = 2
        self.maxStay = 4
        self.popupChance = 0.01
    
    def canPopup(self, activeCount, currentTime):
        # check if this sprite can popup right now.
        if activeCount >= self.maxConcurrent:
            return False
        if not self.stateMachine.isState(self.STATE_HIDDEN):
            return False
        if currentTime - self.lastHiddenTime < self.cooldownDuration:
            return False
        if random() < self.popupChance:
            return True
        return False
    
    def popup(self, currentTime):
        # Make the sprite appear.
        self.stateMachine.setState(self.STATE_APPEARING)
        self.popupTime = currentTime
        self.stayDuration = randint(self.minStay, self.maxStay)
        self.onAppear()
    
    def hide(self, currentTime):
        # Hide the sprite (timeout).
        self.stateMachine.setState(self.STATE_DISAPPEARING)
        self.lastHiddenTime = currentTime
        self.onMiss()
    
    def hit(self, currentTime):
        # Sprite was successfully hit.
        self.stateMachine.setState(self.STATE_DISAPPEARING)
        self.lastHiddenTime = currentTime
        self.onHit()
    
    def update(self, activeCount, currentTime):
        # Update sprite state and handle automatic hiding.
        self.updateAnimation()
        
        # Check if we should auto-hide after staying visible
        if self.stateMachine.isState(self.STATE_VISIBLE):
            if currentTime - self.popupTime >= self.stayDuration:
                self.hide(currentTime)
                return activeCount - 1
        
        # Check if appearing animation finished
        if self.stateMachine.isState(self.STATE_APPEARING):
            if self.isAnimationFinished():
                self.stateMachine.setState(self.STATE_VISIBLE)
        
        # Check if disappearing animation finished
        if self.stateMachine.isState(self.STATE_DISAPPEARING):
            if self.isAnimationFinished():
                self.stateMachine.setState(self.STATE_HIDDEN)
        
        # Try to popup if hidden
        if self.canPopup(activeCount, currentTime):
            self.popup(currentTime)
            return activeCount + 1
        
        return activeCount
    
    def checkClick(self, mouseX, mouseY, activeCount, currentTime):
        if self.stateMachine.isState(self.STATE_VISIBLE):
            # Update rect to current position before checking
            self.rect.topleft = (self.x, self.y)
            if self.containsPoint(mouseX, mouseY):
                self.hit(currentTime)
                return activeCount - 1, True
        return activeCount, False
    
    def isActive(self):
        # Check if sprite counts as active (visible or appearing).
        return self.stateMachine.getState() in [
            self.STATE_APPEARING, 
            self.STATE_VISIBLE
        ]
    
    # Override these in subclasses for custom behavior
    def onAppear(self):
        # Called when sprite starts appearing.
        pass
    
    def onHit(self):
        # Called when sprite is hit.
        pass
    
    def onMiss(self):
        # Called when sprite times out without being hit.
        pass