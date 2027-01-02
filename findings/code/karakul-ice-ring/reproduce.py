"""Prints every measured number in the entry. Run: python reproduce.py"""
import count_scores
import drift
import ring_size
import same_marks

if __name__ == "__main__":
    count_scores.main()
    ring_size.main()
    same_marks.main()
    drift.main()
