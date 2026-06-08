# core/churn.py
from core.overlay import CANNode

def update_overlay_neighbors(nodes):
    """
    Cập nhật lại danh sách láng giềng dựa trên quan hệ tiếp giáp vùng (Adjacency).
    Đảm bảo cấu trúc mạng Overlay P2P đúng theo lý thuyết CAN [3, 4].
    """
    for n in nodes:
        n.neighbors = []
        
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            n1, n2 = nodes[i], nodes[j]
            
            # Kiểm tra sự chồng lấn/khớp nhau trên các trục
            # Một cặp láng giềng phải không có khoảng hở giữa các tọa độ [4, 5]
            x_overlap = not (n1.xmax <= n2.xmin or n1.xmin >= n2.xmax)
            y_overlap = not (n1.ymax <= n2.ymin or n1.ymin >= n2.ymax)
            
            # Hai node là láng giềng nếu chạm cạnh ở một trục và chồng lấn ở trục còn lại [5]
            touch_x = (n1.xmax == n2.xmin or n1.xmin == n2.xmax) and y_overlap
            touch_y = (n1.ymax == n2.ymin or n1.ymin == n2.ymax) and x_overlap
            
            if touch_x or touch_y:
                n1.add_neighbor(n2)
                n2.add_neighbor(n1)
    return nodes

def add_node(nodes):
    """
    Thêm node mới bằng cách chia tách vùng (Split) [6].
    Gia tăng ID node một cách thông minh để tránh trùng tên khi xóa/thêm liên tục.
    """
    if not nodes:
        return nodes
    
    # Chọn node lớn nhất để phân mảnh (Primary Horizontal Fragmentation) [6]
    biggest = max(nodes, key=lambda n: n.area())
    
    width = biggest.xmax - biggest.xmin
    height = biggest.ymax - biggest.ymin
    
    # Tìm ID lớn nhất hiện có để tạo tên mới (Tránh lỗi trùng tên node)
    existing_ids = [int(n.name[1:]) for n in nodes if n.name.startswith("N") and n.name[1:].isdigit()]
    new_id = (max(existing_ids) + 1) if existing_ids else len(nodes) + 1
    
    # Chia tách theo chiều dài hơn để đảm bảo tính Tách biệt (Disjointness) [7, 8]
    if width >= height:
        mid = (biggest.xmin + biggest.xmax) / 2
        n1 = CANNode(biggest.name, biggest.xmin, mid, biggest.ymin, biggest.ymax)
        n2 = CANNode(f"N{new_id}", mid, biggest.xmax, biggest.ymin, biggest.ymax)
    else:
        mid = (biggest.ymin + biggest.ymax) / 2
        n1 = CANNode(biggest.name, biggest.xmin, biggest.xmax, biggest.ymin, mid)
        n2 = CANNode(f"N{new_id}", biggest.xmin, biggest.xmax, mid, biggest.ymax)
    
    # Chuyển giao bản ghi để đảm bảo tính Đầy đủ (Completeness) [6, 9]
    for rec in biggest.records:
        if n1.contains(rec['x'], rec['y']):
            n1.records.append(rec)
        else:
            n2.records.append(rec)
    
    new_nodes = [n for n in nodes if n != biggest]
    new_nodes.extend([n1, n2])
    
    # SỬA LỖI: Bổ sung return và cập nhật topology [3, 10]
    return update_overlay_neighbors(new_nodes)

def remove_node(nodes, node_name):
    """
    Xóa node và gộp vùng (Zone Merging) để đảm bảo tính Tái thiết (Reconstruction) [8, 9].
    Cân bằng tải bằng cách chọn node láng giềng có ít bản ghi nhất (Allocation) [10, 11].
    """
    target = next((n for n in nodes if n.name == node_name), None)
    if not target or len(nodes) <= 1:
        return nodes

    # Chọn node nhận dựa trên tải trọng hiện tại (Số lượng bản ghi) [10]
    if not target.neighbors:
        recipient = min([n for n in nodes if n != target], key=lambda n: len(n.records))
    else:
        recipient = min(target.neighbors, key=lambda n: len(n.records))
    
    # Chuyển giao dữ liệu sang node nhận (Tính Đầy đủ) [6]
    recipient.records.extend(target.records)
    
    # QUAN TRỌNG: Gộp vùng không gian để khôi phục lại tài nguyên (Reconstruction) [7, 8]
    # Node nhận mở rộng ranh giới để bao phủ toàn bộ vùng node cũ
    recipient.xmin = min(recipient.xmin, target.xmin)
    recipient.xmax = max(recipient.xmax, target.xmax)
    recipient.ymin = min(recipient.ymin, target.ymin)
    recipient.ymax = max(recipient.ymax, target.ymax)

    new_nodes = [n for n in nodes if n != target]
    # Cập nhật lại cấu trúc mạng láng giềng lưới (Grid-like) [4, 12]
    return update_overlay_neighbors(new_nodes)