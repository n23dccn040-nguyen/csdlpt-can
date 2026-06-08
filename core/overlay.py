# core/overlay.py

class CANNode:
    def __init__(self, name, xmin, xmax, ymin, ymax):
        self.name = name
        self.xmin = xmin
        self.xmax = xmax
        self.ymin = ymin
        self.ymax = ymax
        self.records = []
        self.neighbors = []

    def contains(self, x, y):
        """Kiểm tra một tọa độ có thuộc vùng quản lý không (Transparency [1])"""
        return (
            self.xmin <= x <= self.xmax and
            self.ymin <= y <= self.ymax
        )

    def center(self):
        return (
            (self.xmin + self.xmax) / 2,
            (self.ymin + self.ymax) / 2
        )

    def add_neighbor(self, node):
        if node not in self.neighbors:
            self.neighbors.append(node)

    def area(self):
        return (self.xmax - self.xmin) * (self.ymax - self.ymin)

def update_neighbors(nodes):
    """
    Hàm cực kỳ quan trọng: Duy trì cấu trúc mạng lưới (Grid) của CAN.
    Xóa bỏ hoàn toàn tình trạng "mạng nhện" [2].
    """
    # 1. Reset láng giềng cũ
    for n in nodes:
        n.neighbors = []
        
    # 2. Duyệt từng cặp để tìm các vùng tiếp giáp thực sự
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            n1, n2 = nodes[i], nodes[j]
            
            # Kiểm tra sự chồng lấn/khớp nhau trên các trục (Overlap check)
            # Điều kiện: Không có khoảng hở giữa các tọa độ
            x_overlap = not (n1.xmax <= n2.xmin or n1.xmin >= n2.xmax)
            y_overlap = not (n1.ymax <= n2.ymin or n1.ymin >= n2.ymax)
            
            # Hai nút là láng giềng nếu chạm cạnh nhau dọc theo 1 trục (Adjacency [2])
            touch_x = (n1.xmax == n2.xmin or n1.xmin == n2.xmax) and y_overlap
            touch_y = (n1.ymax == n2.ymin or n1.ymin == n2.ymax) and x_overlap
            
            if touch_x or touch_y:
                n1.add_neighbor(n2)
                n2.add_neighbor(n1)
    return nodes

def create_initial_nodes():
    """Khởi tạo 4 node ban đầu bao phủ không gian 100x100 [3]"""
    nodes = [
        CANNode("N1", 0, 50, 0, 50),
        CANNode("N2", 50, 100, 0, 50),
        CANNode("N3", 0, 50, 50, 100),
        CANNode("N4", 50, 100, 50, 100),
    ]
    # Sử dụng hàm dùng chung để gán láng giềng đúng logic
    return update_neighbors(nodes)

def strict_distribute(nodes, df):
    """
    Phân tán dữ liệu theo chiến lược Allocation (Cân bằng tải) [4].
    Nếu bản ghi nằm sát ranh giới, gán cho node có ít bản ghi nhất.
    """
    for n in nodes:
        n.records = []
    
    for _, row in df.iterrows():
        x, y = row["x"], row["y"]
        # Tìm tất cả các node chứa tọa độ này
        candidates = [n for n in nodes if n.contains(x, y)]
        if candidates:
            # Biện minh: Chọn node có tải thấp nhất để tránh nghẽn nút cổ chai [4]
            best = min(candidates, key=lambda n: len(n.records))
            best.records.append(row.to_dict())
    
    return nodes