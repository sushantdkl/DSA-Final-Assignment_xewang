"""
|=======================================================|
|   Q1-A  ·  Demo 1                                     |
|   Largest Collinear Customer Set                       |
|=======================================================|
|                                                        |
|   Objective                                            |
|       Given customer site coordinates as (x, y) pairs, |
|       find the biggest subset that lies on one straight |
|       line. Useful for planning delivery corridors.     |
|                                                        |
|   Technique                                            |
|       Slope-hashing with defaultdict.  Each point is   |
|       an anchor; slopes to every later point bucketed. |
|       Largest bucket + 1 for anchor = answer.          |
|                                                        |
|   Complexity                                           |
|       Runtime  ·  O(n²)  — every pair inspected        |
|       Memory   ·  O(n)   — slope map rebuilt per anchor|
|=======================================================|
"""

from collections import defaultdict



def max_points_on_line(points: list[tuple[int, int]]) -> int:
    """
    Scan all point pairs and return the size of the
    largest collinear group.

    Parameters
    ----------
    points : list of (x, y) tuples
        Customer locations on a 2-D surface.

    Returns
    -------
    int
        Count of the biggest collinear subset.
    """

    max_collinear = 1                       # single point = trivial line

    for i in range(len(points)):

        slope_counts = defaultdict(int)     # fresh map per anchor
        x_ref, y_ref = points[i]

        for j in range(i + 1, len(points)):
            x_cur, y_cur = points[j]

            if x_ref == x_cur:              # vertical  →  sentinel key
                gradient = 'inf'
            else:
                gradient = (y_cur - y_ref) / (x_cur - x_ref)

            slope_counts[gradient] += 1
            max_collinear = max(
                max_collinear,
                slope_counts[gradient] + 1   # +1 includes the anchor
            )

    return max_collinear



# ·· run :: three points on y = x  →  expected 3 ··

customer_locations = [(1, 1), (2, 2), (3, 3)]

result = max_points_on_line(customer_locations)

print("Example 1 Output:", result)
