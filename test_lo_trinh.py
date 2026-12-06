from lo_trinh import Route


def test_insert_empty():
    r = Route()
    r.insert(0, "Điểm A")
    assert r.stops() == ["Điểm A"]
    assert len(r) == 1
    assert r.moves == 0


def test_insert_resize():
    r = Route()
    for x in ["A", "B", "C", "D"]:
        r.append(x)
    assert len(r) == 4
    # Mảng đầy (capacity = 4), chèn vào đầu phải mở rộng gấp đôi và dịch 4 phần tử
    r.insert(0, "Đầu")
    assert r.stops() == ["Đầu", "A", "B", "C", "D"]
    assert len(r) == 5
    assert r.moves == 4


def test_insert_negative_index():
    r = Route()
    for x in ["Đón khách", "Bến Thành", "Sân bay"]:
        r.append(x)
    r.insert(-1, "Quận 3")
    assert r.stops() == ["Đón khách", "Bến Thành", "Quận 3", "Sân bay"]
    r.insert(-99, "Đổ xăng")
    assert r.stops() == ["Đổ xăng", "Đón khách", "Bến Thành", "Quận 3", "Sân bay"]


def test_insert_overflow_index():
    r = Route()
    for x in ["A", "B"]:
        r.append(x)
    r.insert(99, "Cuối")
    assert r.stops() == ["A", "B", "Cuối"]
    assert len(r) == 3
    assert r.moves == 0
