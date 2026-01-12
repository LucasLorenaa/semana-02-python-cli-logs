from logtool.parsers.apache import ApacheCombinedParser

def test_parse_basic_line():
    parser = ApacheCombinedParser()
    line = '127.0.0.1 - - [10/Oct/2000:13:55:36 -0700] "GET /x HTTP/1.0" 200 10 "-" "UA"'
    rows = list(parser.parse_lines([line]))
    assert len(rows) == 1
    r = rows[0]
    assert r["ip"] == "127.0.0.1"
    assert r["status"] == 200
    assert r["path"] == "/x"
    assert r["size"] == 10
    assert r["dt"].year == 2000
