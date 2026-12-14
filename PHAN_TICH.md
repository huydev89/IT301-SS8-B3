PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- reversed_copy(playlist): vào Playlist -> trả Playlist mới ngược thứ tự, giữ nguyên bản gốc và tách node (rỗng -> Playlist rỗng).
- reverse_in_place(playlist): vào Playlist -> trả None, đảo liên kết tại chỗ trên các node cũ và đổi head/tail (rỗng -> head = tail = None).

2. Giải pháp 1 (reversed_copy)
Duyệt bản gốc, mỗi bài tạo Node mới chèn vào đầu Playlist mới.
Mã giả: copy = Playlist(); khi cur != None: node = Node(cur.value, copy.head); copy.head = node (cập nhật tail nếu rỗng); cur = cur.next.

3. Giải pháp 2 (reverse_in_place)
Dùng 3 con trỏ prev, cur, nxt đổi chiều cur.next = prev rồi cập nhật head, tail.
Mã giả: tail = head; prev = None; cur = head; khi cur != None: nxt = cur.next; cur.next = prev; prev = cur; cur = nxt; head = prev.

4. So sánh và chọn
- Thời gian: cả hai O(n). Bộ nhớ thêm: GP1 O(n), GP2 O(1).
- "Xem trước" chọn GP1 vì giữ nguyên danh sách gốc (10.000 bài tạo thêm 10.000 node).
- "Áp dụng" chọn GP2 vì đảo tại chỗ, tốn O(1) bộ nhớ (tạo thêm 0 node).

5. Chạy tay đảo tại chỗ (ZM001 -> ZM002 -> ZM003)
- Trước: tail = ZM001, prev = None, cur = ZM001 | ZM001 -> ZM002 -> ZM003 -> None
- Vòng 1: prev = ZM001, cur = ZM002 | ZM001 -> None; ZM002 -> ZM003 -> None
- Vòng 2: prev = ZM002, cur = ZM003 | ZM002 -> ZM001 -> None; ZM003 -> None
- Vòng 3: prev = ZM003, cur = None | head = ZM003 -> ZM002 -> ZM001 -> None (tail = ZM001)
