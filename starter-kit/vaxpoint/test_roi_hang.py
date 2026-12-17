"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    queue = LinkedQueue()

    queue.enqueue("KH01")
    queue.enqueue("KH02")
    queue.enqueue("KH03")

    result = queue.roi_hang("KH03")

    assert result == True
    assert queue.to_list() == ["KH01", "KH02"]
    assert queue.head.value == "KH01"
    assert queue.tail.value == "KH02"
    assert queue._size == 2


def test_roi_khach_tiem_dau_hang():
    queue = LinkedQueue()

    queue.enqueue("KH01")
    queue.enqueue("KH02")
    queue.enqueue("KH03")

    result = queue.roi_hang("KH01")

    assert result == True
    assert queue.to_list() == ["KH02", "KH03"]
    assert queue.head.value == "KH02"
    assert queue.tail.value == "KH03"
    assert queue._size == 2
