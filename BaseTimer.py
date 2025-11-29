import pygame

class BaseTimer:
    # Manages game timing with countdown functionality.
    
    def __init__(self, durationSeconds):
        self.duration = durationSeconds
        self.startTime = None
        self.isRunning = False
        self.isPaused = False
        self.pauseTime = 0
        self.totalPaused = 0
    
    def start(self):
        # Start the timer.
        self.startTime = pygame.time.get_ticks() / 1000
        self.isRunning = True
        self.isPaused = False
    
    def pause(self):
        # Pause the timer.
        if self.isRunning and not self.isPaused:
            self.pauseTime = pygame.time.get_ticks() / 1000
            self.isPaused = True
    
    def resume(self):
        # Resume the timer.
        if self.isPaused:
            pauseDuration = (pygame.time.get_ticks() / 1000) - self.pauseTime
            self.totalPaused += pauseDuration
            self.isPaused = False
    
    def getElapsedTime(self):
        # Get elapsed time in seconds.
        if not self.isRunning:
            return 0
        
        currentTime = pygame.time.get_ticks() / 1000
        if self.isPaused:
            return self.pauseTime - self.startTime - self.totalPaused
        
        return currentTime - self.startTime - self.totalPaused
    
    def getRemainingTime(self):
        # Get remaining time in seconds.
        remaining = self.duration - self.getElapsedTime()
        return max(0, remaining)
    
    def isExpired(self):
        # Check if timer has run out.
        return self.isRunning and self.getRemainingTime() <= 0
    
    def getFormattedTime(self, showMilliseconds=False):
        """Get formatted time string (MM:SS or MM:SS.mmm)."""
        timeLeft = self.getRemainingTime()
        minutes = int(timeLeft // 60)
        seconds = int(timeLeft % 60)
        
        if showMilliseconds:
            milliseconds = int((timeLeft % 1) * 1000)
            return f"{minutes:02d}:{seconds:02d}.{milliseconds:03d}"
        
        return f"{minutes:02d}:{seconds:02d}"