class Box:
    def __init__(self, x, y, z, l, w, h, item_id=None):
        self.x = x
        self.y = y
        self.z = z
        self.l = l
        self.w = w
        self.h = h
        self.x2 = x + l
        self.y2 = y + w
        self.z2 = z + h
        self.item_id = item_id

    def intersects(self, other):
        return (self.x < other.x2 and self.x2 > other.x and
                self.y < other.y2 and self.y2 > other.y and
                self.z < other.z2 and self.z2 > other.z)