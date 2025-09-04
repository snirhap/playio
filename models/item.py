class Item:
    def __init__(self, name, width, height, x, y):
        self.name = name
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Item {self.name} with dimanation {self.width}x{self.height} located at ({self.x}, {self.y}))"
    
    def to_dict(self):
        return {
            "name": self.name,
            "x": self.x,
            "y": self.y,
            "x_center": round(self.x + self.width / 2, 2),
            "y_center": round(self.y + self.height / 2, 2),
            "width": self.width,
            "height": self.height
        }