#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sinh sơ đồ Thực thể Liên kết (ERD) chuẩn Crow's Foot cho 14 bảng MySQL 8.0
của hệ thống CAR:IF Showroom (đồng bộ 100% với 14 lớp @Entity trong com.carif.entity).
Xuất ra tệp: docs/ERD_14_BANG_CAR_SHOWROOM.png
"""

from __future__ import annotations

import heapq
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


FONT_DIR = Path(r"C:\Windows\Fonts")
FONT_REG = str(FONT_DIR / "segoeui.ttf")
FONT_BOLD = str(FONT_DIR / "segoeuib.ttf")
FONT_MONO = str(FONT_DIR / "consola.ttf")
FONT_MONO_BOLD = str(FONT_DIR / "consolab.ttf")


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


# 14 bảng thực tế trích xuất chính xác từ backend/src/main/java/com/carif/entity/*.java
# Grid (col 0..3, row 0..3)
TABLES = [
    # --- COL 0: Định danh RBAC & An ninh SOC SIEM ---
    {
        "name": "roles",
        "group": "auth",
        "subtitle": "RoleEntity • Phân quyền RBAC",
        "col": 0,
        "row": 0,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "code", "VARCHAR(50)"),
            ("", "name", "VARCHAR(100)"),
            ("", "description", "VARCHAR(255)"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "users",
        "group": "auth",
        "subtitle": "UserEntity • Tài khoản & Brute-Force",
        "col": 0,
        "row": 1,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "role_id", "BIGINT -> roles"),
            ("", "full_name", "VARCHAR(150)"),
            ("UK", "email", "VARCHAR(150)"),
            ("", "phone", "VARCHAR(20) NULL"),
            ("", "password_hash", "VARCHAR(255)"),
            ("", "tier", "VARCHAR(80)"),
            ("", "failed_login_attempts", "INT"),
            ("", "is_locked", "TINYINT(1)"),
            ("", "locked_until", "DATETIME NULL"),
            ("", "is_active", "TINYINT(1)"),
            ("", "last_login_at", "DATETIME NULL"),
            ("", "last_login_ip", "VARCHAR(45)"),
            ("", "created_at", "TIMESTAMP"),
            ("", "updated_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "security_events",
        "group": "soc",
        "subtitle": "SecurityEventEntity • SOC SIEM",
        "col": 0,
        "row": 2,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "event_code", "VARCHAR(40)"),
            ("FK", "user_id", "BIGINT NULL"),
            ("", "actor_email", "VARCHAR(150)"),
            ("", "event_type", "VARCHAR(40)"),
            ("", "mitre_technique", "VARCHAR(50)"),
            ("", "threat_score", "INT"),
            ("", "severity", "VARCHAR(20)"),
            ("", "status", "VARCHAR(25)"),
            ("", "ip_address", "VARCHAR(45)"),
            ("", "geo_location", "VARCHAR(150)"),
            ("", "isp_asn", "VARCHAR(150)"),
            ("", "endpoint", "VARCHAR(255)"),
            ("", "user_agent", "VARCHAR(500)"),
            ("", "raw_payload", "JSON NULL"),
            ("", "resolution_note", "TEXT NULL"),
            ("FK", "resolved_by", "BIGINT NULL"),
            ("", "created_at", "DATETIME"),
            ("", "resolved_at", "DATETIME NULL"),
        ],
    },
    {
        "name": "ip_blacklist",
        "group": "soc",
        "subtitle": "IpBlacklistEntity • Tường lửa WAF",
        "col": 0,
        "row": 3,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "ip_address", "VARCHAR(45)"),
            ("", "reason", "VARCHAR(255)"),
            ("", "waf_rule", "VARCHAR(120)"),
            ("", "threat_score", "INT"),
            ("FK", "blocked_by", "BIGINT NULL"),
            ("", "is_active", "TINYINT(1)"),
            ("", "blocked_at", "DATETIME"),
            ("", "expires_at", "DATETIME NULL"),
        ],
    },
    # --- COL 1: Danh mục Thương hiệu, Dòng xe, Phiên bản & 3D ---
    {
        "name": "brands",
        "group": "catalog",
        "subtitle": "BrandEntity • Porsche & BMW",
        "col": 1,
        "row": 0,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "name", "VARCHAR(100)"),
            ("UK", "slug", "VARCHAR(100)"),
            ("", "country", "VARCHAR(100)"),
            ("", "logo_url", "VARCHAR(255)"),
            ("", "status", "VARCHAR(20)"),
            ("", "description", "TEXT NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "car_models",
        "group": "catalog",
        "subtitle": "CarModelEntity • 13 Dòng Siêu xe",
        "col": 1,
        "row": 1,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "brand_id", "BIGINT -> brands"),
            ("UK", "slug", "VARCHAR(120)"),
            ("", "name", "VARCHAR(150)"),
            ("", "segment", "VARCHAR(100)"),
            ("", "model_year", "INT"),
            ("", "hero_image_url", "VARCHAR(500)"),
            ("", "detail_page", "VARCHAR(150)"),
            ("", "badge_label", "VARCHAR(100)"),
            ("", "description", "TEXT NULL"),
            ("", "is_active", "TINYINT(1)"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "car_variants",
        "group": "catalog",
        "subtitle": "CarVariantEntity • Phiên bản & Giá",
        "col": 1,
        "row": 2,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "car_model_id", "BIGINT -> car_models"),
            ("UK", "sku", "VARCHAR(60)"),
            ("UK", "variant_code", "VARCHAR(80)"),
            ("", "variant_name", "VARCHAR(150)"),
            ("", "price_vnd", "DECIMAL(15,2)"),
            ("", "engine_spec", "VARCHAR(255)"),
            ("", "horsepower", "INT"),
            ("", "torque_nm", "INT"),
            ("", "acceleration_sec", "DECIMAL(4,1)"),
            ("", "top_speed_kmh", "INT"),
            ("", "transmission", "VARCHAR(150)"),
            ("", "drivetrain", "VARCHAR(150)"),
            ("", "seats", "INT"),
            ("", "is_default", "TINYINT(1)"),
        ],
    },
    {
        "name": "car_3d_configs",
        "group": "catalog",
        "subtitle": "Car3dConfigEntity • Phối màu GLB 3D",
        "col": 1,
        "row": 3,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "car_model_id", "BIGINT -> car_models"),
            ("UK", "config_code", "VARCHAR(60)"),
            ("", "color_name", "VARCHAR(100)"),
            ("", "color_code", "VARCHAR(40)"),
            ("", "color_hex", "VARCHAR(20)"),
            ("", "wheel_name", "VARCHAR(150)"),
            ("", "caliper_name", "VARCHAR(100)"),
            ("", "interior_name", "VARCHAR(150)"),
            ("", "glb_model_path", "VARCHAR(500)"),
            ("", "paint_keyword", "VARCHAR(60)"),
            ("", "model_scale", "VARCHAR(40)"),
            ("", "option_price_vnd", "DECIMAL(15,2)"),
            ("", "is_default", "TINYINT(1)"),
        ],
    },
    # --- COL 2: CRM Tiếp nhận & Kho Xe VIN ---
    {
        "name": "leads_opportunities",
        "group": "crm",
        "subtitle": "LeadOpportunityEntity • Phễu CRM",
        "col": 2,
        "row": 0,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "user_id", "BIGINT NULL"),
            ("FK", "car_model_id", "BIGINT -> car_models"),
            ("FK", "assigned_admin_id", "BIGINT NULL"),
            ("", "customer_name", "VARCHAR(150)"),
            ("", "customer_phone", "VARCHAR(20)"),
            ("", "customer_email", "VARCHAR(150)"),
            ("", "expected_budget_vnd", "DECIMAL(15,2)"),
            ("", "stage", "VARCHAR(25)"),
            ("", "source", "VARCHAR(80)"),
            ("", "notes", "TEXT NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "test_drives",
        "group": "crm",
        "subtitle": "TestDriveEntity • Hẹn xem xe & Lái thử",
        "col": 2,
        "row": 1,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "booking_code", "VARCHAR(50)"),
            ("FK", "user_id", "BIGINT NULL"),
            ("FK", "car_model_id", "BIGINT -> car_models"),
            ("FK", "vehicle_inventory_id", "BIGINT NULL"),
            ("FK", "handled_by", "BIGINT NULL"),
            ("", "customer_name", "VARCHAR(150)"),
            ("", "customer_phone", "VARCHAR(20)"),
            ("", "customer_email", "VARCHAR(150)"),
            ("", "driver_license_no", "VARCHAR(50)"),
            ("", "preferred_date", "DATE"),
            ("", "preferred_time", "VARCHAR(20)"),
            ("", "drive_location", "VARCHAR(30)"),
            ("", "status", "VARCHAR(20)"),
            ("", "notes", "TEXT NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "vehicle_inventory",
        "group": "inventory",
        "subtitle": "VehicleInventoryEntity • Kho số VIN",
        "col": 2,
        "row": 2,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "car_variant_id", "BIGINT -> car_variants"),
            ("FK", "car_3d_config_id", "BIGINT NULL"),
            ("UK", "vin_number", "VARCHAR(32)"),
            ("", "branch_code", "VARCHAR(20)"),
            ("", "branch_name", "VARCHAR(150)"),
            ("", "warehouse_zone", "VARCHAR(80)"),
            ("", "exterior_color", "VARCHAR(100)"),
            ("", "interior_color", "VARCHAR(100)"),
            ("", "mileage_km", "INT"),
            ("", "status", "VARCHAR(20)"),
            ("", "hold_until", "DATETIME NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    # --- COL 3: Báo giá, Hợp đồng đặt cọc & Hậu mãi ---
    {
        "name": "quotations",
        "group": "sales",
        "subtitle": "QuotationEntity • Báo giá lăn bánh",
        "col": 3,
        "row": 0,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "quote_code", "VARCHAR(50)"),
            ("FK", "user_id", "BIGINT NULL"),
            ("FK", "car_variant_id", "BIGINT -> car_variants"),
            ("FK", "car_3d_config_id", "BIGINT NULL"),
            ("FK", "created_by", "BIGINT NULL"),
            ("", "customer_name", "VARCHAR(150)"),
            ("", "customer_phone", "VARCHAR(20)"),
            ("", "province_code", "VARCHAR(20)"),
            ("", "base_price_vnd", "DECIMAL(15,2)"),
            ("", "registration_tax_vnd", "DECIMAL(15,2)"),
            ("", "plate_fee_vnd", "DECIMAL(15,2)"),
            ("", "addons_total_vnd", "DECIMAL(15,2)"),
            ("", "discount_vnd", "DECIMAL(15,2)"),
            ("", "grand_total_vnd", "DECIMAL(15,2)"),
            ("", "status", "VARCHAR(20)"),
            ("", "valid_until", "DATE NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "orders",
        "group": "sales",
        "subtitle": "OrderEntity • Hợp đồng & Đặt cọc",
        "col": 3,
        "row": 1,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("UK", "order_code", "VARCHAR(50)"),
            ("FK", "user_id", "BIGINT NULL"),
            ("FK", "vehicle_inventory_id", "BIGINT -> inventory"),
            ("FK", "quotation_id", "BIGINT NULL"),
            ("FK", "processed_by", "BIGINT NULL"),
            ("", "customer_name", "VARCHAR(150)"),
            ("", "customer_phone", "VARCHAR(20)"),
            ("", "customer_email", "VARCHAR(150)"),
            ("", "customer_id_card", "VARCHAR(30)"),
            ("", "customer_address", "VARCHAR(255)"),
            ("", "payment_type", "VARCHAR(20)"),
            ("", "total_price_vnd", "DECIMAL(15,2)"),
            ("", "deposit_amount_vnd", "DECIMAL(15,2)"),
            ("", "paid_amount_vnd", "DECIMAL(15,2)"),
            ("", "payment_method", "VARCHAR(30)"),
            ("", "payment_status", "VARCHAR(20)"),
            ("", "delivery_status", "VARCHAR(20)"),
            ("", "transaction_ref", "VARCHAR(100)"),
            ("", "notes", "TEXT NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
    {
        "name": "after_sales_care",
        "group": "sales",
        "subtitle": "AfterSalesCareEntity • Hậu mãi VIP",
        "col": 3,
        "row": 2,
        "cols": [
            ("PK", "id", "BIGINT AI"),
            ("FK", "order_id", "BIGINT NULL"),
            ("FK", "vehicle_inventory_id", "BIGINT NULL"),
            ("FK", "user_id", "BIGINT NULL"),
            ("", "care_type", "VARCHAR(30)"),
            ("", "customer_name", "VARCHAR(150)"),
            ("", "customer_phone", "VARCHAR(20)"),
            ("", "car_label", "VARCHAR(150)"),
            ("", "milestone_or_gift", "VARCHAR(255)"),
            ("", "due_date", "DATE"),
            ("", "estimated_fee_vnd", "DECIMAL(15,2)"),
            ("", "status", "VARCHAR(20)"),
            ("", "notes", "TEXT NULL"),
            ("", "created_at", "TIMESTAMP"),
        ],
    },
]

# Mối quan hệ (parent, child, fk_col_in_child, relation_kind, parent_side, child_side)
# relation_kind: 'jpa' = @ManyToOne @JoinColumn thực tế | 'ref' = khóa ngoại logic (ID tham chiếu)
RELATIONS = [
    # Auth & SOC
    ("roles", "users", "role_id", "jpa", "right", "left"),
    ("users", "security_events", "user_id", "ref", "bottom", "top"),
    ("users", "ip_blacklist", "blocked_by", "ref", "left", "left"),
    # Catalog & Inventory
    ("brands", "car_models", "brand_id", "jpa", "bottom", "top"),
    ("car_models", "car_variants", "car_model_id", "jpa", "bottom", "top"),
    ("car_models", "car_3d_configs", "car_model_id", "jpa", "left", "left"),
    ("car_variants", "vehicle_inventory", "car_variant_id", "jpa", "right", "left"),
    ("car_3d_configs", "vehicle_inventory", "car_3d_config_id", "jpa", "right", "bottom"),
    # CRM & Test drives
    ("car_models", "leads_opportunities", "car_model_id", "jpa", "right", "left"),
    ("car_models", "test_drives", "car_model_id", "jpa", "right", "left"),
    ("vehicle_inventory", "test_drives", "vehicle_inventory_id", "jpa", "top", "bottom"),
    # Quotations, Orders & After-sales
    ("car_variants", "quotations", "car_variant_id", "jpa", "right", "left"),
    ("car_3d_configs", "quotations", "car_3d_config_id", "jpa", "right", "bottom"),
    ("vehicle_inventory", "orders", "vehicle_inventory_id", "jpa", "right", "left"),
    ("quotations", "orders", "quotation_id", "ref", "bottom", "top"),
    ("orders", "after_sales_care", "order_id", "ref", "bottom", "top"),
    ("vehicle_inventory", "after_sales_care", "vehicle_inventory_id", "ref", "right", "left"),
    # Logical user_id links across CRM/Sales
    ("users", "leads_opportunities", "user_id", "ref", "top", "top"),
    ("users", "test_drives", "user_id", "ref", "right", "left"),
    ("users", "quotations", "user_id", "ref", "top", "top"),
    ("users", "orders", "user_id", "ref", "bottom", "bottom"),
    ("users", "after_sales_care", "user_id", "ref", "bottom", "bottom"),
]

GROUP_COLORS = {
    "auth": {"header": "#1E3A8A", "badge_bg": "#DBEAFE", "badge_fg": "#1E40AF", "border": "#3B82F6"},
    "catalog": {"header": "#0F766E", "badge_bg": "#CCFBF1", "badge_fg": "#115E59", "border": "#14B8A6"},
    "inventory": {"header": "#0369A1", "badge_bg": "#E0F2FE", "badge_fg": "#075985", "border": "#0EA5E9"},
    "crm": {"header": "#B45309", "badge_bg": "#FEF3C7", "badge_fg": "#92400E", "border": "#F59E0B"},
    "sales": {"header": "#6D28D9", "badge_bg": "#EDE9FE", "badge_fg": "#5B21B6", "border": "#8B5CF6"},
    "soc": {"header": "#991B1B", "badge_bg": "#FEE2E2", "badge_fg": "#991B1B", "border": "#EF4444"},
}


def compute_layout():
    card_w = 570
    header_h = 68
    row_h = 31
    bottom_pad = 12
    col_gap = 210
    row_gap = 145
    margin_x = 130
    top_banner_h = 235

    # Measure each card height
    cards = {}
    grid = {c: {} for c in range(4)}
    for tbl in TABLES:
        h = header_h + len(tbl["cols"]) * row_h + bottom_pad
        info = {**tbl, "w": card_w, "h": h}
        cards[tbl["name"]] = info
        grid[tbl["col"]][tbl["row"]] = info

    # Determine row heights per column? No, use max height in each grid row so gutters align horizontally!
    row_heights = [0] * 4
    for c in range(4):
        for r, info in grid[c].items():
            row_heights[r] = max(row_heights[r], info["h"])

    col_x = [margin_x + c * (card_w + col_gap) for c in range(4)]
    row_y = [top_banner_h]
    for r in range(3):
        row_y.append(row_y[-1] + row_heights[r] + row_gap)

    for name, info in cards.items():
        c, r = info["col"], info["row"]
        info["x"] = col_x[c]
        info["y"] = row_y[r]

    canvas_w = col_x[-1] + card_w + margin_x
    canvas_h = row_y[-1] + row_heights[-1] + 150
    return cards, canvas_w, canvas_h, header_h, row_h


def build_grid_router(cards, canvas_w, canvas_h, cell=18):
    gw = canvas_w // cell + 2
    gh = canvas_h // cell + 2
    blocked = [[False] * gw for _ in range(gh)]
    edge_penalty = [[0] * gw for _ in range(gh)]

    pad = 18
    for info in cards.values():
        x0 = max(0, (info["x"] - pad) // cell)
        x1 = min(gw - 1, (info["x"] + info["w"] + pad) // cell)
        y0 = max(0, (info["y"] - pad) // cell)
        y1 = min(gh - 1, (info["y"] + info["h"] + pad) // cell)
        for gy in range(y0, y1 + 1):
            for gx in range(x0, x1 + 1):
                blocked[gy][gx] = True
                # Mark halo
        for gy in range(max(0, y0 - 1), min(gh, y1 + 2)):
            for gx in range(max(0, x0 - 1), min(gw, x1 + 2)):
                edge_penalty[gy][gx] += 6

    used_cells = [[0] * gw for _ in range(gh)]
    return gw, gh, blocked, edge_penalty, used_cells, cell


def port_point(info, side, offset_idx, total_same_side, header_h, row_h, col_name=None):
    # Attach near specific FK/PK column if left/right, else distribute along edge
    x0, y0, w, h = info["x"], info["y"], info["w"], info["h"]
    if side in ("left", "right") and col_name:
        idx = next((i for i, c in enumerate(info["cols"]) if c[1] == col_name), 0)
        py = y0 + header_h + idx * row_h + row_h // 2
        px = x0 if side == "left" else x0 + w
        return px, py
    frac = (offset_idx + 1) / (total_same_side + 1)
    if side == "top":
        return int(x0 + w * frac), y0
    if side == "bottom":
        return int(x0 + w * frac), y0 + h
    if side == "left":
        return x0, int(y0 + header_h + (h - header_h) * frac)
    return x0 + w, int(y0 + header_h + (h - header_h) * frac)


def out_point(px, py, side, dist=30):
    if side == "left":
        return px - dist, py
    if side == "right":
        return px + dist, py
    if side == "top":
        return px, py - dist
    return px, py + dist


def route_orthogonal(router_state, p1, p2):
    gw, gh, blocked, edge_penalty, used_cells, cell = router_state
    sx, sy = max(1, min(gw - 2, p1[0] // cell)), max(1, min(gh - 2, p1[1] // cell))
    tx, ty = max(1, min(gw - 2, p2[0] // cell)), max(1, min(gh - 2, p2[1] // cell))

    # Temporarily ensure start & end cells are passable
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    pq = []
    best = {}
    parent = {}
    for d_idx, (dx, dy) in enumerate(dirs):
        state = (sx, sy, d_idx)
        best[state] = 0
        heapq.heappush(pq, (abs(tx - sx) + abs(ty - sy), 0, sx, sy, d_idx))

    found_state = None
    while pq:
        _, cost, x, y, d_idx = heapq.heappop(pq)
        if cost > best.get((x, y, d_idx), 10**9):
            continue
        if x == tx and y == ty:
            found_state = (x, y, d_idx)
            break
        for nd_idx, (dx, dy) in enumerate(dirs):
            nx, ny = x + dx, y + dy
            if not (1 <= nx < gw - 1 and 1 <= ny < gh - 1):
                continue
            if (nx, ny) not in ((sx, sy), (tx, ty)) and blocked[ny][nx]:
                continue
            step_cost = 1 + edge_penalty[ny][nx] + used_cells[ny][nx] * 65
            if nd_idx != d_idx:
                step_cost += 6  # bend penalty
            ncost = cost + step_cost
            nstate = (nx, ny, nd_idx)
            if ncost < best.get(nstate, 10**9):
                best[nstate] = ncost
                parent[nstate] = (x, y, d_idx)
                h = abs(tx - nx) + abs(ty - ny)
                heapq.heappush(pq, (ncost + h, ncost, nx, ny, nd_idx))

    if not found_state:
        return [p1, ((p1[0] + p2[0]) // 2, p1[1]), ((p1[0] + p2[0]) // 2, p2[1]), p2]

    path = []
    cur = found_state
    while cur in parent:
        path.append((cur[0], cur[1]))
        cur = parent[cur]
    path.append((sx, sy))
    path.reverse()

    for gx, gy in path:
        used_cells[gy][gx] += 1

    pts = [p1]
    for gx, gy in path[1:-1]:
        pts.append((gx * cell + cell // 2, gy * cell + cell // 2))
    pts.append(p2)

    # Simplify collinear points & enforce strictly orthogonal segments
    ortho = [pts[0]]
    for pt in pts[1:]:
        prev = ortho[-1]
        if pt[0] != prev[0] and pt[1] != prev[1]:
            ortho.append((pt[0], prev[1]))
        ortho.append(pt)

    clean = [ortho[0]]
    for pt in ortho[1:]:
        if len(clean) >= 2:
            a, b = clean[-2], clean[-1]
            if (a[0] == b[0] == pt[0]) or (a[1] == b[1] == pt[1]):
                clean[-1] = pt
                continue
        if pt != clean[-1]:
            clean.append(pt)
    return clean


def draw_dashed_line(draw: ImageDraw.ImageDraw, pts, color, width=3, dash=12, gap=8):
    for a, b in zip(pts[:-1], pts[1:]):
        x1, y1 = a
        x2, y2 = b
        dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        if dist == 0:
            continue
        ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
        pos = 0.0
        while pos < dist:
            end = min(dist, pos + dash)
            sx, sy = x1 + ux * pos, y1 + uy * pos
            ex, ey = x1 + ux * end, y1 + uy * end
            draw.line([(sx, sy), (ex, ey)], fill=color, width=width)
            pos += dash + gap


def draw_crows_foot(draw: ImageDraw.ImageDraw, edge_pt, dir_side: str, kind: str, color: str):
    """Vẽ đầu ký hiệu Crow's Foot: kind='one' (||) hoặc 'many' (o|<)."""
    ex, ey = edge_pt
    dx, dy = {"left": (-1, 0), "right": (1, 0), "top": (0, -1), "bottom": (0, 1)}[dir_side]
    px, py = -dy, dx  # vector vuông góc

    if kind == "one":
        # Two perpendicular ticks: 1 and only 1
        for d in (8, 16):
            cx, cy = ex + dx * d, ey + dy * d
            draw.line([(cx - px * 9, cy - py * 9), (cx + px * 9, cy + py * 9)], fill=color, width=3)
    else:
        # Crow's foot fork touching entity border + small circle at d=18
        tip_x, tip_y = ex + dx * 16, ey + dy * 16
        draw.line([(tip_x, tip_y), (ex + dx * 1 + px * 10, ey + dy * 1 + py * 10)], fill=color, width=3)
        draw.line([(tip_x, tip_y), (ex + dx * 1 - px * 10, ey + dy * 1 - py * 10)], fill=color, width=3)
        draw.line([(tip_x, tip_y), (ex, ey)], fill=color, width=3)
        cx, cy = ex + dx * 22, ey + dy * 22
        r = 5
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#F8FAFC", outline=color, width=2)


def draw_erd():
    cards, canvas_w, canvas_h, header_h, row_h = compute_layout()
    img = Image.new("RGB", (canvas_w, canvas_h), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    f_title = load_font(FONT_BOLD, 34)
    f_sub = load_font(FONT_REG, 20)
    f_tbl = load_font(FONT_BOLD, 24)
    f_tbl_sub = load_font(FONT_REG, 15)
    f_col = load_font(FONT_MONO, 16)
    f_col_b = load_font(FONT_MONO_BOLD, 16)
    f_tag = load_font(FONT_BOLD, 13)
    f_legend = load_font(FONT_REG, 16)
    f_legend_b = load_font(FONT_BOLD, 16)

    # Background subtle dot grid
    for gx in range(40, canvas_w, 40):
        for gy in range(170, canvas_h - 40, 40):
            draw.point((gx, gy), fill="#CBD5E1")

    # Top Title Header Bar
    draw.rectangle([0, 0, canvas_w, 140], fill="#0F172A")
    draw.rectangle([0, 136, canvas_w, 140], fill="#3B82F6")
    draw.text((80, 28), "SƠ ĐỒ THỰC THỂ LIÊN KẾT (ERD) — CSDL MYSQL 8.0: car_showroom (14 BẢNG THỰC TẾ)", fill="#FFFFFF", font=f_title)
    draw.text(
        (80, 78),
        "Đồng bộ 100% với 14 lớp @Entity trong backend/src/main/java/com/carif/entity • Hệ thống Showroom Siêu xe CAR:IF (Porsche & BMW)",
        fill="#94A3B8",
        font=f_sub,
    )

    # Count ports on top/bottom/left/right per table for clean spreading
    side_counts = {}
    for rel in RELATIONS:
        p_tbl, c_tbl, fk_col, kind, p_side, c_side = rel
        side_counts.setdefault((p_tbl, p_side), []).append(rel)
        side_counts.setdefault((c_tbl, c_side), []).append(rel)

    router_state = build_grid_router(cards, canvas_w, canvas_h, cell=18)

    # Draw relationship connectors FIRST (behind table drop-shadows, though router avoids boxes!)
    for rel in RELATIONS:
        p_tbl, c_tbl, fk_col, kind, p_side, c_side = rel
        p_info = cards[p_tbl]
        c_info = cards[c_tbl]
        p_list = side_counts[(p_tbl, p_side)]
        c_list = side_counts[(c_tbl, c_side)]
        p_idx = p_list.index(rel)
        c_idx = c_list.index(rel)

        p_edge = port_point(p_info, p_side, p_idx, len(p_list), header_h, row_h, col_name="id" if p_side in ("left", "right") else None)
        c_edge = port_point(c_info, c_side, c_idx, len(c_list), header_h, row_h, col_name=fk_col if c_side in ("left", "right") else None)
        p_out = out_point(p_edge[0], p_edge[1], p_side, 32)
        c_out = out_point(c_edge[0], c_edge[1], c_side, 32)

        mid_pts = route_orthogonal(router_state, p_out, c_out)
        full_pts = [p_edge, p_out] + mid_pts[1:-1] + [c_out, c_edge]

        line_color = "#1E293B" if kind == "jpa" else "#6366F1"
        if kind == "jpa":
            draw.line(full_pts, fill=line_color, width=3, joint="curve")
        else:
            draw_dashed_line(draw, full_pts, line_color, width=2, dash=10, gap=7)

        draw_crows_foot(draw, p_edge, p_side, "one", line_color)
        draw_crows_foot(draw, c_edge, c_side, "many", line_color)

    # Draw Table Cards
    for tbl in TABLES:
        info = cards[tbl["name"]]
        x, y, w, h = info["x"], info["y"], info["w"], info["h"]
        pal = GROUP_COLORS[info["group"]]

        # Soft shadow
        draw.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], radius=14, fill="#CBD5E1")
        # Card background & border
        draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="#FFFFFF", outline=pal["border"], width=3)
        # Header fill (rounded top + flat bottom)
        draw.rounded_rectangle([x, y, x + w, y + header_h], radius=14, fill=pal["header"])
        draw.rectangle([x, y + header_h - 14, x + w, y + header_h], fill=pal["header"])

        draw.text((x + 18, y + 10), info["name"], fill="#FFFFFF", font=f_tbl)
        draw.text((x + 18, y + 42), info["subtitle"], fill="#E2E8F0", font=f_tbl_sub)

        # Columns
        for idx, (tag, cname, ctype) in enumerate(info["cols"]):
            ry = y + header_h + idx * row_h
            if idx % 2 == 1:
                draw.rectangle([x + 3, ry, x + w - 3, ry + row_h], fill="#F8FAFC")
            if idx > 0:
                draw.line([(x + 8, ry), (x + w - 8, ry)], fill="#E2E8F0", width=1)

            # Key badge
            if tag == "PK":
                draw.rounded_rectangle([x + 14, ry + 6, x + 50, ry + row_h - 6], radius=4, fill="#FEF3C7", outline="#D97706", width=1)
                draw.text((x + 21, ry + 7), "PK", fill="#92400E", font=f_tag)
            elif tag == "FK":
                draw.rounded_rectangle([x + 14, ry + 6, x + 50, ry + row_h - 6], radius=4, fill="#E0E7FF", outline="#4F46E5", width=1)
                draw.text((x + 21, ry + 7), "FK", fill="#3730A3", font=f_tag)
            elif tag == "UK":
                draw.rounded_rectangle([x + 14, ry + 6, x + 50, ry + row_h - 6], radius=4, fill="#DCFCE7", outline="#16A34A", width=1)
                draw.text((x + 20, ry + 7), "UK", fill="#166534", font=f_tag)

            name_font = f_col_b if tag in ("PK", "FK", "UK") else f_col
            name_color = "#0F172A" if tag in ("PK", "FK") else "#1E293B"
            draw.text((x + 62, ry + 7), cname, fill=name_color, font=name_font)

            # Right-align type string
            bbox = draw.textbbox((0, 0), ctype, font=f_col)
            tw = bbox[2] - bbox[0]
            draw.text((x + w - 16 - tw, ry + 7), ctype, fill="#475569", font=f_col)

    # Footer Legend Bar
    ly = canvas_h - 95
    draw.rounded_rectangle([80, ly, canvas_w - 80, canvas_h - 28], radius=12, fill="#FFFFFF", outline="#CBD5E1", width=2)
    lx = 110
    draw.text((lx, ly + 20), "CHÚ THÍCH:", fill="#0F172A", font=f_legend_b)
    lx += 130
    legends = [
        ("auth", "Định danh & RBAC (roles, users)"),
        ("catalog", "Danh mục Xe & 3D (brands, car_models, car_variants, car_3d_configs)"),
        ("inventory", "Kho VIN (vehicle_inventory)"),
        ("crm", "CRM Tiếp nhận (leads_opportunities, test_drives)"),
        ("sales", "Báo giá & Hậu mãi (quotations, orders, after_sales_care)"),
        ("soc", "An ninh SOC SIEM & WAF (security_events, ip_blacklist)"),
    ]
    # Two rows in legend bar
    for i, (grp, lbl) in enumerate(legends[:3]):
        bx = lx + i * 720
        by = ly + 10
        draw.rounded_rectangle([bx, by + 2, bx + 20, by + 22], radius=4, fill=GROUP_COLORS[grp]["header"])
        draw.text((bx + 28, by), lbl, fill="#334155", font=f_legend)
    for i, (grp, lbl) in enumerate(legends[3:]):
        bx = lx + i * 720
        by = ly + 38
        draw.rounded_rectangle([bx, by + 2, bx + 20, by + 22], radius=4, fill=GROUP_COLORS[grp]["header"])
        draw.text((bx + 28, by), lbl, fill="#334155", font=f_legend)

    # Line notation legend on right side
    rx = canvas_w - 690
    draw.line([(rx, ly + 21), (rx + 60, ly + 21)], fill="#1E293B", width=3)
    draw.text((rx + 72, ly + 10), "Nét liền: Khóa ngoại JPA (@ManyToOne @JoinColumn)", fill="#0F172A", font=f_legend)
    draw_dashed_line(draw, [(rx, ly + 49), (rx + 60, ly + 49)], "#6366F1", width=2, dash=8, gap=6)
    draw.text((rx + 72, ly + 38), "Nét đứt: Khóa ngoại logic tham chiếu ID (user_id, order_id...)", fill="#4338CA", font=f_legend)

    out_path = Path(__file__).resolve().parent / "ERD_14_BANG_CAR_SHOWROOM.png"
    img.save(str(out_path), format="PNG", optimize=True)
    print(f"Generated crisp ERD ({img.size[0]}x{img.size[1]}) at: {out_path}")


if __name__ == "__main__":
    draw_erd()
