class UserNode:
    def __init__(self, name):
        self.name = name
        self.friends = []
    
    def __repr__(self):
        return self.name