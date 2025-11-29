class StateMachine:
    # Simple state machine for managing sprite states.
    
    def __init__(self, initialState=None):
        self.currentState = initialState
        self.previousState = None
        self.stateCallbacks = {}
    
    def setState(self, newState):
        # Change to a new state.
        if newState != self.currentState:
            self.previousState = self.currentState
            self.currentState = newState
            
            # Call state enter callback if registered
            if newState in self.stateCallbacks:
                self.stateCallbacks[newState]()
    
    def registerCallback(self, state, callback):
        # Register a callback function for when entering a state
        self.stateCallbacks[state] = callback
    
    def isState(self, state):
        # Check if currently in a specific state.
        return self.currentState == state
    
    def getState(self):
        # Get the current state
        return self.currentState