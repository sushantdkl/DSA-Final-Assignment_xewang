"""
|=======================================================|
|   Q1-A  ·  Demo 2                                     |
|   Mixed Coordinate Collinear Check                    |
|=======================================================|
|                                                        |
|   Objective                                            |
|       Same slope-hashing algorithm applied to a more   |
|       varied coordinate set where only a few points    |
|       share a single line.                             |
|                                                        |
|   Technique                                            |
|       For each anchor compute slopes to all successors |
|       and bucket them via hash map.  Largest bucket    |
|       plus one equals the answer.                      |
|                                                        |
|   Complexity                                           |
|       Runtime  ·  O(n²)  — all pairs inspected         |
|       Memory   ·  O(n)   — slope map per anchor        |
|=======================================================|
"""

from collections import defaultdict



def max_points_on_line(points: list[tuple[int, int]]) -> int:
    """
    Calculate the maximum number of coordinates on one line.

    Parameters
    ----------
    points : list of (x, y) tuples
        Customer locations on a 2-D plane.

    Returns
    -------
    int
        Biggest collinear subset size.
    """

    max_collinear = 1                       # trivially one point

    for i in range(len(points)):

        slope_counts = defaultdict(int)     # new table per anchor
        x_ref, y_ref = points[i]

        for j in range(i + 1, len(points)):
            x_cur, y_cur = points[j]

            if x_ref == x_cur:              # vertical — undefined slope
                gradient = 'inf'
            else:
                gradient = (y_cur - y_ref) / (x_cur - x_ref)

            slope_counts[gradient] += 1

            max_collinear = max(
                max_collinear,
                slope_counts[gradient] + 1
            )

    return max_collinear



# ·· run :: six locations, best collinear = 4 ··
# (1,1),(3,2),(5,3) share slope 0.5

customer_locations = [(1, 1), (3, 2), (5, 3), (4, 1), (2, 3), (1, 4)]

result = max_points_on_line(customer_locations)

print("Example 2 Output:", result)
