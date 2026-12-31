from sportspipe.core.ids import request_hash


def test_request_hash_is_sorted_and_stable():
    first = request_hash("apisports", "/games", {"season": "2025", "league": 10})
    second = request_hash("apisports", "/games", {"league": 10, "season": "2025"})
    assert first == second
    assert len(first) == 64

