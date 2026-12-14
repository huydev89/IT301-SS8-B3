from dao_nguoc import Playlist, reversed_copy, reverse_in_place


def make(codes):
    p = Playlist()
    for c in codes:
        p.add_last(c)
    return p


def nodes(p):
    res, cur = [], p.head
    while cur is not None:
        res.append(cur)
        cur = cur.next
    return res


def check(p, codes):
    assert [n.value for n in nodes(p)] == codes and p.size == len(codes)
    if codes:
        assert p.tail is nodes(p)[-1] and p.tail.next is None
    else:
        assert p.head is None and p.tail is None


def test_copy():
    check(reversed_copy(make(["ZM001", "ZM002", "ZM003", "ZM004"])), ["ZM004", "ZM003", "ZM002", "ZM001"])


def test_doc_lap():
    p = make(["ZM001", "ZM002", "ZM003"])
    before = nodes(p)
    copy = reversed_copy(p)
    check(p, ["ZM001", "ZM002", "ZM003"])
    assert nodes(p) == before and not set(map(id, nodes(copy))) & set(map(id, before))
    copy.add_last("ZM009")
    p.add_last("ZM004")
    check(copy, ["ZM003", "ZM002", "ZM001", "ZM009"])
    check(p, ["ZM001", "ZM002", "ZM003", "ZM004"])


def test_in_place():
    p = make(["ZM001", "ZM002", "ZM003", "ZM004"])
    assert reverse_in_place(p) is None
    check(p, ["ZM004", "ZM003", "ZM002", "ZM001"])


def test_giu_node():
    p = make(["ZM001", "ZM002", "ZM003"])
    before = nodes(p)
    reverse_in_place(p)
    assert nodes(p) == before[::-1]


def test_tail():
    p = make(["ZM001", "ZM002", "ZM003"])
    reverse_in_place(p)
    assert p.head.value == "ZM003" and p.tail.value == "ZM001"
    p.add_last("ZM004")
    check(p, ["ZM003", "ZM002", "ZM001", "ZM004"])


def test_rong_va_mot():
    empty = Playlist()
    reverse_in_place(empty)
    check(empty, [])
    check(reversed_copy(empty), [])
    one = make(["ZM001"])
    reverse_in_place(one)
    check(one, ["ZM001"])
    check(reversed_copy(one), ["ZM001"])
    one.add_last("ZM002")
    check(one, ["ZM001", "ZM002"])


def test_hai_lan():
    p = make(["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"])
    reverse_in_place(p)
    reverse_in_place(p)
    check(p, ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"])
    check(reversed_copy(reversed_copy(p)), ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"])


def test_trung():
    p = make(["ZM001", "ZM002", "ZM001"])
    check(reversed_copy(p), ["ZM001", "ZM002", "ZM001"])
    reverse_in_place(p)
    check(p, ["ZM001", "ZM002", "ZM001"])
