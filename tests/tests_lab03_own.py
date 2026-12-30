from src.qc import classify_read, trim_low_quality

def test_classify_read_length_boundary():
    # Test boundary for length: 499 rejects, 500 does not reject
    assert classify_read(499, 5, 50.0) == 'reject'
    assert classify_read(500, 5, 50.0) == 'pass'

def test_classify_read_n_count_boundary():
    # Test boundary for N count: 10 N is fine, 11 N triggers review
    assert classify_read(600, 10, 50.0) == 'pass'
    assert classify_read(600, 11, 50.0) == 'review'

def test_trim_low_quality_tail():
    # Test 3' low-quality tail trimming
    quals = [30, 32, 35, 12, 10]
    # Threshold is 20 by default; 12 and 10 at the end should be trimmed off
    assert trim_low_quality(quals, threshold=20) == 3