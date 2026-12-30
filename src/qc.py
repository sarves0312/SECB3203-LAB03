def classify_read(length, n_count, gc, *, min_len=500, max_n=10, gc_range=(30.0, 70.0)):
    """
    Classify a sequencing read as 'reject', 'review', or 'pass' 
    based on length, N count, and GC percentage rules.
    """
    if length < min_len:
        return 'reject'
    
    elif n_count > max_n or gc < gc_range[0] or gc > gc_range[1]:
        return 'review'
    
    else:
        return 'pass'


def qc_summary(records):
    """
    Takes a list of records (dictionaries with length, n_count, and gc_percent),
    classifies each one, and returns a dictionary counting pass, review, and reject records.
    """
    counts = {'pass': 0, 'review': 0, 'reject': 0}
    
    for record in records:
        length = int(record['length'])
        n_count = int(record['n_count'])
        gc = float(record['gc_percent'])
        
        decision = classify_read(length, n_count, gc)
        
        counts[decision] += 1
        
    return counts


def trim_low_quality(quals, threshold=20):
    """
    Returns the index where the 3' low-quality tail starts (number of bases to keep).
    Moves left from the end while quality is below the threshold using a while loop.
    """
    end = len(quals)
    
    while end > 0 and quals[end - 1] < threshold:
        end -= 1
        
    return end