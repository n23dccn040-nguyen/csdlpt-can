Mô phỏng Mạng Content Addressable Network (CAN)
Dự án này là một hệ thống mô phỏng mạng Content Addressable Network (CAN) — một dạng bảng băm phân tán (DHT) hoạt động trên không gian tọa độ Cartesian 2 chiều
. Hệ thống được xây dựng để lưu trữ và quản lý dữ liệu sản phẩm dựa trên các thuộc tính định lượng là Giá (Price) và Đánh giá (Rating)
.
📌 Tổng quan hệ thống
Không gian mạng được định nghĩa là một mặt phẳng tọa độ 100×100:
Trục X (Giá): Ánh xạ từ giá sản phẩm thực tế sang dải tọa độ 0−100
.
Trục Y (Đánh giá): Ánh xạ từ điểm đánh giá thực tế sang dải tọa độ 0−100
.
Node: Mỗi node chịu trách nhiệm quản lý một vùng hình chữ nhật và lưu trữ các bản ghi (records) nằm trong vùng tọa độ đó
.
✨ Tính năng nổi bật
1. Quản lý Node & Cân bằng tải (Load Balancing)
Khởi tạo: Hệ thống bắt đầu với 4 node gốc chia đều không gian ban đầu
.
Thêm Node (Load-based Split): Khi thêm node mới, hệ thống sẽ tìm node đang chứa nhiều bản ghi nhất (Heaviest Load) để thực hiện chia đôi vùng quản lý, giúp phân phối lại dữ liệu đồng đều
.
Xóa Node: Khi một node rời khỏi mạng, nó sẽ chuyển giao toàn bộ dữ liệu cho node lân cận có tải lượng thấp nhất để đảm bảo không mất mát dữ liệu
.
2. Thuật toán Định tuyến Tham lam (Greedy Routing)
Tìm kiếm đường đi ngắn nhất giữa các node bằng cách tính khoảng cách Euclidean từ tâm của các node lân cận đến tọa độ mục tiêu
.
Hỗ trợ trực quan hóa từng bước nhảy (hop) của yêu cầu tìm kiếm trên sơ đồ mạng
.
3. Dashboard Trực quan hóa
Không gian 2D (Plotly): Hiển thị phân chia vùng của các node và vị trí các điểm dữ liệu
.
Cấu trúc Topology (NetworkX): Hiển thị các kết nối láng giềng giữa các node và đường đi định tuyến
.
Metrics: Theo dõi các chỉ số thời gian thực như Tổng số Node, Tổng số bản ghi và Số bước nhảy trung bình (Avg Hops)
.
📂 Cấu trúc mã nguồn
csdlpt-can/
├── core/                    # Logic cốt lõi của mạng CAN
│   ├── overlay.py           # Định nghĩa Node và khởi tạo mạng
│   ├── routing.py           # Thuật toán định tuyến Greedy
│   ├── churn.py             # Logic thêm (split) và xóa (merge) node
│   ├── metrics.py           # Tính toán hiệu suất (Avg Hops)
│   └── data_manager.py      # Tạo và quản lý dữ liệu bản ghi
├── visualization/           # Các module hiển thị đồ họa
│   ├── can_space.py         # Trực quan hóa không gian tọa độ 2D
│   └── networkx_view.py     # Trực quan hóa topology và routing path
├── data/                    # Thư mục lưu trữ dữ liệu
│   └── can_data.csv         # Tệp dữ liệu sản phẩm mẫu
├── app.py                   # Giao diện chính chạy bằng Streamlit
├── generate_data.py         # Script khởi tạo và chuẩn hóa dữ liệu gốc
└── requirements.txt         # Danh sách thư viện cần thiết
🚀 Hướng dẫn cài đặt và khởi chạy
1. Cài đặt thư viện
Yêu cầu Python 3.8 trở lên. Sử dụng pip để cài đặt các gói phụ thuộc
:
pip install streamlit pandas plotly networkx matplotlib
2. Khởi tạo dữ liệu
Bạn cần chạy script này để tạo tệp CSV dữ liệu sản phẩm với tọa độ đã được chuẩn hóa về dải 0−100
:
python generate_data.py
3. Chạy ứng dụng Dashboard
Khởi động giao diện web tương tác
:
streamlit run app.py
📊 Chỉ số đánh giá
Average Hops: Đo lường độ trễ trung bình của mạng khi thực hiện tìm kiếm
.
Load Distribution: Quan sát bảng "Thông tin Node" để đánh giá hiệu quả của cơ chế chia tách dựa trên tải trọng (số lượng bản ghi trên mỗi node)
