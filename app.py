# app.py
import streamlit as st
import pandas as pd

from core.overlay import create_initial_nodes, strict_distribute
from core.routing import greedy_route
from core.metrics import calculate_average_hops
from core.churn import add_node, remove_node
from core.data_manager import add_random_records

from visualization.can_space import draw_can_space
from visualization.networkx_view import (
    draw_networkx_topology,
    draw_networkx_path
)

st.set_page_config(page_title="CAN", layout="wide")

st.title("Content Addressable Network (CAN)")

st.markdown("""
- **X**: Giá sản phẩm  
- **Y**: Đánh giá  
- Mỗi node quản lý một vùng hình chữ nhật
""")

if "df" not in st.session_state:
    st.session_state.df = pd.read_csv("data/can_data.csv")

df = st.session_state.df

if "nodes" not in st.session_state:
    nodes = create_initial_nodes()
    strict_distribute(nodes, df)
    st.session_state.nodes = nodes

if "searched_product" not in st.session_state:
    st.session_state.searched_product = None

nodes = st.session_state.nodes

st.sidebar.header("Điều khiển CAN")

st.sidebar.subheader("Thao tác Node")

if st.sidebar.button("Thêm Node mới"):
    st.session_state.nodes = add_node(st.session_state.nodes)
    strict_distribute(st.session_state.nodes, st.session_state.df)
    st.rerun()

st.sidebar.subheader("Mở rộng dữ liệu")

if st.sidebar.button("Thêm 50 bản ghi"):
    st.session_state.df = add_random_records(
        st.session_state.df,
        st.session_state.nodes,
        50
    )
    strict_distribute(st.session_state.nodes, st.session_state.df)
    st.rerun()

st.sidebar.subheader("Xóa Node")

node_names = [node.name for node in nodes]
selected_node = st.sidebar.selectbox("Chọn Node", node_names)

if st.sidebar.button("Xóa Node đã chọn"):
    st.session_state.nodes = remove_node(st.session_state.nodes, selected_node)
    strict_distribute(st.session_state.nodes, st.session_state.df)
    st.rerun()

nodes = st.session_state.nodes

st.sidebar.subheader("Định tuyến tìm kiếm")

product_id = st.sidebar.text_input("Mã sản phẩm", "P0001")

if st.sidebar.button("Tìm kiếm"):
    st.session_state.searched_product = product_id

avg_hops = calculate_average_hops(df, nodes, greedy_route)
total_records = sum(len(node.records) for node in nodes)

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("Tổng số Node", len(nodes))

with m2:
    st.metric("Tổng số bản ghi", total_records)

with m3:
    st.metric("Avg Hops", f"{avg_hops:.2f}")

with m4:
    st.metric(
        "Sản phẩm đang tìm",
        st.session_state.searched_product if st.session_state.searched_product else "-"
    )

st.markdown("---")
st.header("Mô phỏng định tuyến")

if st.session_state.searched_product is not None:
    record = df[df["product_id"] == st.session_state.searched_product]

    if not record.empty:
        row = record.iloc[0]
        path = greedy_route(nodes[0], row["x"], row["y"])

        owner = None
        for node in nodes:
            if node.contains(row["x"], row["y"]):
                owner = node.name
                break

        st.success("Định tuyến thành công")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Sản phẩm đích", st.session_state.searched_product)

        with c2:
            st.metric("Số bước nhảy", len(path))

        with c3:
            st.metric("Node đích", owner)

        st.subheader("Đường đi định tuyến")
        st.code("  →  ".join(path))

        st.subheader("Minh họa đường đi")
        path_fig = draw_networkx_path(nodes, path)
        st.pyplot(path_fig)

        st.subheader("Tọa độ mục tiêu")
        cc1, cc2 = st.columns(2)

        with cc1:
            st.info(f"x = {row['x']:.4f}")

        with cc2:
            st.info(f"y = {row['y']:.4f}")

        st.subheader("Giải thích định tuyến")
        st.write(f"""
            Yêu cầu bắt đầu từ NODE {path[0]}  
            và được chuyển tiếp theo thuật toán greedy  
            qua các node lân cận cho đến NODE {owner},  
            nơi chứa dữ liệu của tọa độ mục tiêu.
        """)

    else:
        st.error("Không tìm thấy mã sản phẩm")

else:
    st.warning("Vui lòng nhập mã sản phẩm để mô phỏng định tuyến")

st.markdown("---")
st.header("Trực quan hóa CAN")

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Không gian tọa độ 2D")
    fig = draw_can_space(df, nodes)
    st.plotly_chart(fig, use_container_width=True)

with right_col:
    st.subheader("Cấu trúc mạng overlay")
    topology_fig = draw_networkx_topology(nodes)
    st.pyplot(topology_fig)

st.markdown("---")
st.header("Thông tin Node")

node_data = []

for node in nodes:
    node_data.append({
        "Node": node.name,
        "Số bản ghi": len(node.records),
        "Vùng X": f"{node.xmin:.2f} → {node.xmax:.2f}",
        "Vùng Y": f"{node.ymin:.2f} → {node.ymax:.2f}",
        "Node lân cận": ", ".join([n.name for n in node.neighbors])
    })

node_df = pd.DataFrame(node_data)
st.dataframe(node_df, use_container_width=True)

st.markdown("---")
st.header("Dữ liệu mẫu theo Node")

for node in nodes:
    with st.expander(f"NODE {node.name}"):
        if len(node.records) == 0:
            st.warning("Không có dữ liệu")
        else:
            sample_products = [r["product_id"] for r in node.records[:10]]
            st.write(sample_products)