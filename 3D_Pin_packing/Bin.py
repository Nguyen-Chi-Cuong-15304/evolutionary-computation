from Box import Box
print("Box imported")

class Bin:
    def __init__(self, length, width, height):
        self.l = length
        self.w = width
        self.h = height
        self.packed_boxes = []
        self.volume_filled = 0

    def can_place(self, new_box_dim, x, y, z):
        nl, nw, nh = new_box_dim
        if x < 0 or y < 0 or z < 0 or \
           x + nl > self.l or y + nw > self.w or z + nh > self.h:
            return False
        temp_box = Box(x, y, z, nl, nw, nh)
        for packed_box in self.packed_boxes:
            if temp_box.intersects(packed_box):
                return False
        return True

# Tìm vị trí đặt hộp với một hướng cụ thể
    def find_placement_for_orientation(self, orientation, item_id):
        nl, nw, nh = orientation
        anchor_points = set([(0, 0, 0)])
        for pb in self.packed_boxes:
            anchor_points.add((pb.x2, pb.y, pb.z))
            anchor_points.add((pb.x, pb.y2, pb.z))
            anchor_points.add((pb.x, pb.y, pb.z2))
        sorted_anchors = sorted(list(anchor_points), key=lambda p: (p[2], p[1], p[0]))
        for x, y, z in sorted_anchors:
            if self.can_place(orientation, x, y, z):
                new_box = Box(x, y, z, nl, nw, nh, item_id)
                self.packed_boxes.append(new_box)
                self.volume_filled += nl * nw * nh
                return True
        return False

# Tính toán độ sử dụng thể tích của thùng
    def get_utilization(self):
        bin_volume = self.l * self.w * self.h
        if bin_volume == 0: return 0
        return self.volume_filled / bin_volume