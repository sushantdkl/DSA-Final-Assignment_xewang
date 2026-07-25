# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  DSA Final Assignment  %%  Report Generator
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#
# %% PURPOSE
#     Generates an APA 7-styled Word document (.docx) report
#     covering every question in the DSA coursework.
#
# %% OUTPUT
#     DSA_Final_Assignment_Report.docx   (inside project folder)
#
# %% DEPENDENCY
#     python-docx

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os


# ..................................................................
#   Output configuration
# ..................................................................

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(SCRIPT_DIR, "DSA_Final_Assignment_Report.docx")

BLACK     = RGBColor(0x00, 0x00, 0x00)
FONT_NAME = "Times New Roman"
FONT_SIZE = Pt(12)

doc = Document()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  APA 7 Styles Setup
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

# %% 1-inch margins on all sides --
for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1)
    section.right_margin  = Inches(1)

# %% Normal style --
style           = doc.styles["Normal"]
style.font.name = FONT_NAME
style.font.size = FONT_SIZE
style.font.color.rgb = BLACK
pf              = style.paragraph_format
pf.space_after  = Pt(0)
pf.space_before = Pt(0)
pf.line_spacing = 2.0            # double-spaced per APA 7

# %% Heading 1  (APA Level 1):  Centered, Bold, Title Case --
h1                     = doc.styles["Heading 1"]
h1.font.name           = FONT_NAME
h1.font.size           = FONT_SIZE
h1.font.color.rgb      = BLACK
h1.font.bold           = True
h1.font.italic         = False
h1.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
h1.paragraph_format.space_before = Pt(12)
h1.paragraph_format.space_after  = Pt(12)
h1.paragraph_format.line_spacing = 2.0

# %% Heading 2  (APA Level 2):  Left-Aligned, Bold --
h2                     = doc.styles["Heading 2"]
h2.font.name           = FONT_NAME
h2.font.size           = FONT_SIZE
h2.font.color.rgb      = BLACK
h2.font.bold           = True
h2.font.italic         = False
h2.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.LEFT
h2.paragraph_format.space_before = Pt(12)
h2.paragraph_format.space_after  = Pt(6)
h2.paragraph_format.line_spacing = 2.0

# %% Heading 3  (APA Level 3):  Left-Aligned, Bold Italic --
h3                     = doc.styles["Heading 3"]
h3.font.name           = FONT_NAME
h3.font.size           = FONT_SIZE
h3.font.color.rgb      = BLACK
h3.font.bold           = True
h3.font.italic         = True
h3.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.LEFT
h3.paragraph_format.space_before = Pt(12)
h3.paragraph_format.space_after  = Pt(6)
h3.paragraph_format.line_spacing = 2.0


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  Helper Utilities
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

def add_apa_paragraph(document, text, bold=False, italic=False, indent=False):
    """Insert an APA-formatted paragraph into the document."""
    p = document.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    run.font.color.rgb = BLACK
    run.bold   = bold
    run.italic = italic
    return p


def add_shaded_cell(cell, text, shade_color="000000", font_color="FFFFFF",
                    bold=True, size=12):
    """Populate a table cell with shading and styled text."""
    shading = parse_xml(
        '<w:shd {} w:fill="{}"/>'.format(nsdecls("w"), shade_color)
    )
    cell._tc.get_or_add_tcPr().append(shading)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run(text)
    run.bold      = bold
    run.font.size = Pt(size)
    run.font.name = FONT_NAME
    run.font.color.rgb = RGBColor(
        int(font_color[:2], 16),
        int(font_color[2:4], 16),
        int(font_color[4:], 16),
    )


def add_code_block(document, code_text, title=None):
    """Insert a grey-background code block, optionally preceded by a title."""
    if title:
        p = document.add_paragraph()
        p.paragraph_format.line_spacing = 2.0
        run = p.add_run(title)
        run.bold      = True
        run.font.size = Pt(10)
        run.font.color.rgb = BLACK
        run.font.name = FONT_NAME

    tbl = document.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    shading = parse_xml(
        '<w:shd {} w:fill="F2F2F2"/>'.format(nsdecls("w"))
    )
    cell._tc.get_or_add_tcPr().append(shading)

    # Black border
    tc_pr = cell._tc.get_or_add_tcPr()
    borders_xml = (
        '<w:tcBorders {}>'
        '  <w:top w:val="single" w:sz="4" w:color="000000"/>'
        '  <w:left w:val="single" w:sz="4" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="4" w:color="000000"/>'
        '  <w:right w:val="single" w:sz="4" w:color="000000"/>'
        '</w:tcBorders>'
    ).format(nsdecls("w"))
    tc_pr.append(parse_xml(borders_xml))

    lines = code_text.strip().split("\n")
    if len(lines) > 40:
        display = "\n".join(lines[:40]) + "\n\n    # ... (remaining code continues) ..."
    else:
        display = "\n".join(lines)

    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.0       # single-spaced code
    run = p.add_run(display)
    run.font.name = "Courier New"
    run.font.size = Pt(9)
    run.font.color.rgb = BLACK
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)

    document.add_paragraph()       # spacer


def add_image_placeholder(document, caption, width_inches=5.5, height_inches=2.5):
    """Insert a bordered placeholder box for a screenshot."""
    tbl = document.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell       = tbl.cell(0, 0)
    cell.width = Inches(width_inches)

    # Light grey background
    shading = parse_xml(
        '<w:shd {} w:fill="F0F0F0"/>'.format(nsdecls("w"))
    )
    cell._tc.get_or_add_tcPr().append(shading)

    # Black border
    tc_pr = cell._tc.get_or_add_tcPr()
    borders_xml = (
        '<w:tcBorders {}>'
        '  <w:top w:val="single" w:sz="6" w:color="000000"/>'
        '  <w:left w:val="single" w:sz="6" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="6" w:color="000000"/>'
        '  <w:right w:val="single" w:sz="6" w:color="000000"/>'
        '</w:tcBorders>'
    ).format(nsdecls("w"))
    tc_pr.append(parse_xml(borders_xml))

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 2.0

    run1 = p.add_run("\n\n[ INSERT SCREENSHOT HERE ]\n\n")
    run1.font.size = Pt(12)
    run1.font.name = FONT_NAME
    run1.font.color.rgb = BLACK
    run1.bold = True

    run2 = p.add_run(caption + "\n\n")
    run2.font.size = Pt(11)
    run2.font.color.rgb = BLACK
    run2.italic    = True
    run2.font.name = FONT_NAME

    document.add_paragraph()


def add_complexity_table(document, time_c, space_c):
    """Insert a two-row complexity analysis table (APA-style)."""
    add_apa_paragraph(document, "Table: Complexity Analysis", bold=True, italic=True)

    tbl = document.add_table(rows=3, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.style     = "Table Grid"

    add_shaded_cell(tbl.cell(0, 0), "Metric",     size=11)
    add_shaded_cell(tbl.cell(0, 1), "Complexity",  size=11)

    data = [("Time Complexity", time_c), ("Space Complexity", space_c)]
    for r, (metric, val) in enumerate(data, 1):
        tbl.cell(r, 0).text = metric
        tbl.cell(r, 1).text = val
        for cell in tbl.rows[r].cells:
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 2.0
                for run in p.runs:
                    run.font.size     = Pt(11)
                    run.font.name     = FONT_NAME
                    run.font.color.rgb = BLACK

    document.add_paragraph()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  APA 7 Title Page
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

for _ in range(6):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0

# %% Course title  (centered, bold) --
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Programming for Developers")
run.bold      = True
run.font.size = FONT_SIZE
run.font.name = FONT_NAME
run.font.color.rgb = BLACK

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("STW5008CEM \u2014 Final Coursework Assignment")
run.bold      = True
run.font.size = FONT_SIZE
run.font.name = FONT_NAME
run.font.color.rgb = BLACK

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 2.0
run = p.add_run("Data Structures and Algorithms")
run.font.size = FONT_SIZE
run.font.name = FONT_NAME
run.font.color.rgb = BLACK

doc.add_paragraph().paragraph_format.line_spacing = 2.0

# %% Student information --
info_lines = [
    "[Your Full Name]",
    "[Your Student ID]",
    "Department of Computing",
    "[University Name]",
    "Module Leader: [Module Leader Name]",
    "Submission Date: [Date]",
]
for line in info_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run(line)
    run.font.size = FONT_SIZE
    run.font.name = FONT_NAME
    run.font.color.rgb = BLACK

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  Table of Contents
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Table of Contents", level=1)

toc_items = [
    "1. Question 1A \u2014 Maximum Collinear Customer Locations",
    "    1.1 Example 1: Simple Collinear Case",
    "    1.2 Example 2: Mixed Input (Non-trivial)",
    "2. Question 1B \u2014 Marketing Keyword Segmentation",
    "    2.1 Example 1: Basic Tourism Query",
    "    2.2 Example 2: Overlapping Keywords",
    "    2.3 Example 3: Edge Case (No Valid Segmentation)",
    "3. Question 2 \u2014 HydroNet Power Analyzer (Binary Tree Max Path Sum)",
    "    3.1 Task 1: Simple 3-Node Tree",
    "    3.2 Task 2: Extended 5-Node Tree",
    "4. Question 3 \u2014 AgriTrade Profit Engine (Stock Trading DP)",
    "5. Question 4 \u2014 Nepal Smart Grid Load Distribution",
    "    5.1 Task 1: Full Pipeline (Data Model + Greedy Allocation)",
    "    5.2 Task 2: Hourly Energy Allocation",
    "6. Question 5 \u2014 Tourist Spot Optimizer & Weather Collector",
    "    6.1 Part A: Heuristic vs Brute Force Comparison",
    "    6.2 Part B: Multi-threaded Weather Data Collector",
    "7. Question 6 \u2014 RescueRoute Network Optimization",
    "    7.1 Part B (6.2b): Safest Path Finder (Dijkstra)",
    "    7.2 Part C (6.3c): Max Flow Throughput (Edmonds-Karp)",
    "8. Conclusion",
    "References",
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.line_spacing = 2.0
    for run in p.runs:
        run.font.size     = FONT_SIZE
        run.font.name     = FONT_NAME
        run.font.color.rgb = BLACK

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 1A  --  Max Collinear Points
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 1A \u2014 Maximum Collinear Customer Locations", level=1)

doc.add_heading("Problem Statement", level=2)
add_apa_paragraph(
    doc,
    "Given a set of customer locations represented as 2D coordinates, determine the maximum "
    "number of customers that lie on the same straight line. This is useful for planning "
    "an optimal delivery route that serves the most customers in a single pass.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=2)
add_apa_paragraph(
    doc,
    "For every pair of points, the slope between them is computed. Points sharing the same slope "
    "relative to a reference point are collinear. A hashmap (defaultdict) groups points by "
    "slope. For each reference point, the maximum group size plus one for the reference itself "
    "gives the count of collinear points through that reference. The global maximum across "
    "all reference points is the answer.",
    indent=True,
)
add_apa_paragraph(
    doc,
    "Special Case: Vertical lines (undefined slope) are handled by using the string \"inf\" "
    "as the slope key.",
    indent=True,
)

add_complexity_table(
    doc,
    "O(n\u00b2) \u2014 nested iteration over all point pairs",
    "O(n) \u2014 slope dictionary per reference point",
)

# %% Example 1 --
doc.add_heading("Example 1: Simple Collinear Case", level=2)
add_apa_paragraph(doc, "Input: [(1,1), (2,2), (3,3)]", indent=True)
add_apa_paragraph(doc, "Expected Output: 3 (all points lie on y = x)", indent=True)

q1a_code = (
    "from collections import defaultdict\n"
    "\n"
    "def max_points_on_line(points):\n"
    "    max_collinear = 1\n"
    "    for i in range(len(points)):\n"
    "        slope_counts = defaultdict(int)\n"
    "        x_ref, y_ref = points[i]\n"
    "        for j in range(i + 1, len(points)):\n"
    "            x_cur, y_cur = points[j]\n"
    "            if x_ref == x_cur:\n"
    "                gradient = 'inf'\n"
    "            else:\n"
    "                gradient = (y_cur - y_ref) / (x_cur - x_ref)\n"
    "            slope_counts[gradient] += 1\n"
    "            max_collinear = max(max_collinear, slope_counts[gradient] + 1)\n"
    "    return max_collinear\n"
    "\n"
    "customer_locations = [(1, 1), (2, 2), (3, 3)]\n"
    "result = max_points_on_line(customer_locations)\n"
    'print("Example 1 Output:", result)'
)
add_code_block(doc, q1a_code, "Code Snippet \u2014 slope_check_q1a.py")
add_image_placeholder(doc, "Figure 1. Console output of slope_check_q1a.py showing result = 3")

# %% Example 2 --
doc.add_heading("Example 2: Mixed Input (Non-trivial)", level=2)
add_apa_paragraph(
    doc,
    "Input: [(1,1), (3,2), (5,3), (4,1), (2,3), (1,4)]",
    indent=True,
)
add_apa_paragraph(
    doc,
    "Expected Output: 3 (points (1,1), (3,2), (5,3) are collinear with slope 0.5)",
    indent=True,
)

q1a2_code = (
    "customer_locations = [(1, 1), (3, 2), (5, 3), (4, 1), (2, 3), (1, 4)]\n"
    "result = max_points_on_line(customer_locations)\n"
    'print("Example 2 Output:", result)'
)
add_code_block(doc, q1a2_code, "Code Snippet \u2014 slope_demo_q1a.py (same algorithm, different input)")
add_image_placeholder(doc, "Figure 2. Console output of slope_demo_q1a.py showing result = 3")

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 1B  --  Keyword Segmentation
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 1B \u2014 Marketing Keyword Segmentation", level=1)

doc.add_heading("Problem Statement", level=2)
add_apa_paragraph(
    doc,
    "Given a concatenated search query (e.g., \"nepaltrekkingguide\") and a dictionary of "
    "valid marketing keywords, find all possible ways to split the query into valid keyword "
    "sequences. This helps a digital marketing platform suggest relevant keyword combinations.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=2)
add_apa_paragraph(
    doc,
    "Backtracking with memoisation is employed. At each position in the string, every dictionary "
    "word is tried as a prefix. If it matches, the algorithm recurses on the remaining substring. "
    "Memoisation via a dictionary cache avoids recomputing overlapping sub-problems, significantly "
    "improving performance on inputs with many shared suffixes.",
    indent=True,
)

add_complexity_table(
    doc,
    "O(n \u00d7 m \u00d7 k) \u2014 n=query length, m=dict size, k=avg results",
    "O(n \u00d7 k) \u2014 memo table stores segmentation lists per suffix",
)

# %% Example 1 --
doc.add_heading("Example 1: Basic Tourism Query", level=2)
add_apa_paragraph(doc, "Query: \"nepaltrekkingguide\"", indent=True)
add_apa_paragraph(doc, "Dictionary: [\"nepal\", \"trekking\", \"guide\", \"nepaltrekking\"]", indent=True)
add_apa_paragraph(
    doc,
    "Expected: Two segmentations \u2014 \"nepal trekking guide\" and \"nepaltrekking guide\"",
    indent=True,
)

q1b_code = (
    "def keyword_segmentation(user_query, dictionary):\n"
    "    word_set = set(dictionary)\n"
    "    memo = {}\n"
    "\n"
    "    def backtrack(remaining):\n"
    "        if remaining in memo:\n"
    "            return memo[remaining]\n"
    '        if remaining == "":\n'
    '            return [""]\n'
    "        segmentations = []\n"
    "        for word in word_set:\n"
    "            if remaining.startswith(word):\n"
    "                suffix = remaining[len(word):]\n"
    "                sub_results = backtrack(suffix)\n"
    "                for segment in sub_results:\n"
    "                    if segment:\n"
    '                        segmentations.append(word + " " + segment)\n'
    "                    else:\n"
    "                        segmentations.append(word)\n"
    "        memo[remaining] = segmentations\n"
    "        return segmentations\n"
    "    return backtrack(user_query)\n"
    "\n"
    'user_query = "nepaltrekkingguide"\n'
    'dictionary = ["nepal", "trekking", "guide", "nepaltrekking"]\n'
    "print(keyword_segmentation(user_query, dictionary))"
)
add_code_block(doc, q1b_code, "Code Snippet \u2014 segment_words_q1b.py")
add_image_placeholder(doc, "Figure 3. Console output showing both valid segmentations")

# %% Example 2 --
doc.add_heading("Example 2: Overlapping Keywords", level=2)
add_apa_paragraph(doc, "Query: \"visitkathmandunepal\"", indent=True)
add_apa_paragraph(
    doc,
    "Dictionary: [\"visit\", \"kathmandu\", \"nepal\", \"visitkathmandu\", \"kathmandunepal\"]",
    indent=True,
)
add_apa_paragraph(
    doc,
    "The overlapping compound keywords (\"visitkathmandu\", \"kathmandunepal\") create "
    "multiple valid decompositions, demonstrating the algorithm's ability to enumerate all possibilities.",
    indent=True,
)
add_image_placeholder(doc, "Figure 4. Console output of segment_combo_q1b.py showing multiple segmentations")

# %% Example 3 --
doc.add_heading("Example 3: Edge Case \u2014 No Valid Segmentation", level=2)
add_apa_paragraph(doc, "Query: \"everesthikingtrail\"", indent=True)
add_apa_paragraph(doc, "Dictionary: [\"everest\", \"hiking\", \"trek\"]", indent=True)
add_apa_paragraph(
    doc,
    "Since \"trail\" is not in the dictionary, no complete segmentation exists. "
    "The algorithm returns an empty list [].",
    indent=True,
)
add_image_placeholder(doc, "Figure 5. Console output of segment_edge_q1b.py showing empty list []")

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 2  --  HydroNode Max Path Sum
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 2 \u2014 HydroNet Power Analyzer (Binary Tree Max Path Sum)", level=1)

doc.add_heading("Problem Statement", level=2)
add_apa_paragraph(
    doc,
    "Hydropower stations are arranged in a binary tree structure. Each node holds a power "
    "output value (can be negative for high-cost maintenance sites). The goal is to find the "
    "path through the tree that yields the maximum sum of power values.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=2)
add_apa_paragraph(
    doc,
    "Post-order DFS traversal is used. At each node, the best single-branch extension "
    "(for parent use) and the best \"through\" path (left + node + right) are computed. "
    "A global maximum is tracked across all nodes. Negative branches are clamped to zero "
    "since it is better to exclude them. This is essentially a modified Kadane's algorithm "
    "adapted for tree paths.",
    indent=True,
)
add_apa_paragraph(
    doc,
    "Data Structure: Binary tree (HydroNode class with power, left, right attributes).",
    indent=True,
)

add_complexity_table(
    doc,
    "O(n) \u2014 each node visited once via DFS",
    "O(h) \u2014 recursion stack depth = tree height",
)

# %% Task 1 --
doc.add_heading("Task 1: Simple 3-Node Tree", level=2)
add_apa_paragraph(doc, "Tree: root=1, left=2, right=3", indent=True)
add_apa_paragraph(doc, "Expected: Max path sum = 6 (path: 2 \u2192 1 \u2192 3)", indent=True)

q2_code = (
    "class HydroNode:\n"
    "    def __init__(self, power):\n"
    "        self.power = power\n"
    "        self.left = None\n"
    "        self.right = None\n"
    "\n"
    "class MaxPowerCalculator:\n"
    "    def __init__(self):\n"
    "        self.max_power = float('-inf')\n"
    "\n"
    "    def calculate_max_power(self, node):\n"
    "        self.max_power = float('-inf')\n"
    "        self._compute_max(node)\n"
    "        return self.max_power\n"
    "\n"
    "    def _compute_max(self, node):\n"
    "        if node is None:\n"
    "            return 0\n"
    "        left_gain = max(self._compute_max(node.left), 0)\n"
    "        right_gain = max(self._compute_max(node.right), 0)\n"
    "        through_path_sum = node.power + left_gain + right_gain\n"
    "        self.max_power = max(self.max_power, through_path_sum)\n"
    "        return node.power + max(left_gain, right_gain)"
)
add_code_block(doc, q2_code, "Code Snippet \u2014 Core Algorithm (water_net_mini_q2.py)")
add_image_placeholder(
    doc,
    "Figure 6. GUI screenshot of HydroNet Power Analyzer (Task 1) \u2014 Charcoal / Emerald theme showing Max Net Power = 6",
)

# %% Task 2 --
doc.add_heading("Task 2: Extended 5-Node Tree", level=2)
add_apa_paragraph(doc, "Tree Structure:", indent=True)
add_apa_paragraph(
    doc,
    "         -10 (root)\n"
    "         /  \\\n"
    "        9    20\n"
    "            /  \\\n"
    "          15    7",
)
add_apa_paragraph(
    doc,
    "Expected: Max path sum = 42 (path: 15 \u2192 20 \u2192 7). "
    "The negative root (-10) is excluded from the optimal path because "
    "including it would reduce the total sum.",
    indent=True,
)
add_image_placeholder(
    doc,
    "Figure 7. GUI screenshot of HydroNet Analyzer (Task 2) \u2014 Midnight Blue / Silver theme showing Max Net Power = 42",
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 3  --  AgriTrade
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 3 \u2014 AgriTrade Profit Engine (Stock Trading DP)", level=1)

doc.add_heading("Problem Statement", level=2)
add_apa_paragraph(
    doc,
    "A farmer tracks daily commodity prices (in NPR). Given a limit of at most K "
    "buy-sell transactions, the task is to determine the maximum profit achievable. This is a "
    "classic dynamic programming problem adapted to an agricultural trading context.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=2)
add_apa_paragraph(
    doc,
    "Dynamic Programming with two state arrays is used. buy[t] represents the best balance "
    "after the t-th BUY (maximising held value), and sell[t] represents the best balance "
    "after the t-th SELL (maximising cash). When K >= n/2, unlimited trades are allowed, "
    "and a simpler greedy approach captures every upward price movement.",
    indent=True,
)

add_complexity_table(
    doc,
    "O(n x K) \u2014 iterate over prices x transactions; O(n) when K >= n/2",
    "O(K) \u2014 two arrays of length K+1",
)

q3_code = (
    "def max_profit(max_trades, daily_prices):\n"
    "    if not daily_prices or max_trades == 0:\n"
    "        return 0\n"
    "    num_days = len(daily_prices)\n"
    "\n"
    "    # Greedy shortcut when trades are unlimited\n"
    "    if max_trades >= num_days // 2:\n"
    "        total_profit = 0\n"
    "        for day in range(1, num_days):\n"
    "            if daily_prices[day] > daily_prices[day - 1]:\n"
    "                total_profit += daily_prices[day] - daily_prices[day - 1]\n"
    "        return total_profit\n"
    "\n"
    "    # DP approach\n"
    "    buy = [-float('inf')] * (max_trades + 1)\n"
    "    sell = [0] * (max_trades + 1)\n"
    "\n"
    "    for price in daily_prices:\n"
    "        for t in range(1, max_trades + 1):\n"
    "            buy[t] = max(buy[t], sell[t - 1] - price)\n"
    "            sell[t] = max(sell[t], buy[t] + price)\n"
    "\n"
    "    return sell[max_trades]"
)
add_code_block(doc, q3_code, "Code Snippet \u2014 crop_market_q3.py")
add_apa_paragraph(
    doc,
    "Test Case: K=2, Prices=[2000, 4000, 1000] -> Expected Profit: NPR 2,000",
    indent=True,
)
add_image_placeholder(
    doc,
    "Figure 8. GUI screenshot of AgriTrade Profit Engine \u2014 Forest Green / Cream theme showing computed profit",
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 4  --  Smart Grid
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 4 \u2014 Nepal Smart Grid Load Distribution", level=1)

doc.add_heading("Problem Statement", level=2)
add_apa_paragraph(
    doc,
    "The task is to model Nepal's electricity grid with multiple energy sources (Solar, Hydro, "
    "Diesel) and hourly district demands (Sectors A, B, C). The objective is to optimise "
    "source-to-district allocation to minimise cost while satisfying demand within a +/-10% tolerance.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=2)
add_apa_paragraph(
    doc,
    "A greedy allocation strategy is employed. For each time slot, energy sources active "
    "during that hour are filtered. Active sources are sorted by unit cost (cheapest first). "
    "The algorithm greedily allocates from the cheapest source, filling district demands until "
    "the source's capacity is exhausted. The allocation is validated against a +/-10% tolerance. "
    "A breakdown of which sources served each district is displayed.",
    indent=True,
)

add_complexity_table(
    doc,
    "O(H x S x D) \u2014 H=hours, S=sources, D=districts",
    "O(H x D) \u2014 results stored per hour per district",
)

# %% Task 1 --
doc.add_heading("Task 1: Full Pipeline (Data Model + Greedy Allocation)", level=2)
add_apa_paragraph(
    doc,
    "This task covers the entire pipeline: (a) data modelling \u2014 parsing demand and source "
    "inputs, (b) data presentation via Treeview tables, (c) the greedy allocation algorithm, "
    "(d) constraint validation within +/-10%, and (e) human-readable output with source breakdown.",
    indent=True,
)

q4_code = (
    "# Greedy allocation core logic\n"
    "for source in active_sources:\n"
    "    for district in districts:\n"
    "        needed = districts[district] - allocation[district]\n"
    "        available = source_caps[source['id']]\n"
    "        if needed > 0 and available > 0:\n"
    "            grab = min(needed, available)\n"
    "            allocation[district] += grab\n"
    "            source_caps[source['id']] -= grab\n"
    "            if grab > 0:\n"
    "                breakdown[district].append(\n"
    "                    f\"{source['type']}: {int(grab)}kWh\"\n"
    "                )"
)
add_code_block(doc, q4_code, "Code Snippet \u2014 Greedy Allocation Core (power_alloc_q4.py)")

add_apa_paragraph(doc, "Default Test Data:", bold=True)
add_apa_paragraph(
    doc,
    "Demand: Hour 6 (20,15,25), Hour 17 (30,35,40), Hour 22 (15,10,20). "
    "Sources: S1-Solar (50kW, 6-18, Rs.1.0), S2-Hydro (40kW, 0-24, Rs.1.5), S3-Diesel (60kW, 17-23, Rs.3.0).",
    indent=True,
)

add_image_placeholder(
    doc,
    "Figure 9. GUI screenshot of Smart Grid Task 1 \u2014 Teal / Slate theme with data loaded",
)
add_image_placeholder(
    doc,
    "Figure 10. GUI screenshot of Smart Grid Task 1 \u2014 Teal / Slate Optimized Results with source breakdown",
)

# %% Task 2 --
doc.add_heading("Task 2: Hourly Energy Allocation", level=2)
add_apa_paragraph(
    doc,
    "A focused view of the hourly allocation process. The program parses demand and source data, "
    "performs the greedy allocation per time slot, and displays results in a clean Treeview table.",
    indent=True,
)
add_image_placeholder(
    doc,
    "Figure 11. GUI screenshot of Smart Grid Task 2 \u2014 Indigo / Peach theme showing allocation",
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 5  --  Tourist Optimizer & Weather Collector
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 5 \u2014 Tourist Spot Optimizer and Weather Collector", level=1)

# %% Part A --
doc.add_heading("Part A: Heuristic vs Brute Force Comparison", level=2)

doc.add_heading("Problem Statement", level=3)
add_apa_paragraph(
    doc,
    "A tourist in Kathmandu has limited time, budget, and specific interests. The goal is to "
    "select and order tourist spots to maximise interest match while respecting constraints. "
    "Two approaches are compared: a greedy heuristic and an exhaustive brute-force search.",
    indent=True,
)

doc.add_heading("Algorithms Compared", level=3)

# Algorithm comparison table
add_apa_paragraph(doc, "Table: Algorithm Comparison", bold=True, italic=True)
algo_tbl = doc.add_table(rows=4, cols=3)
algo_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
algo_tbl.style = "Table Grid"

headers = ["Aspect", "Heuristic (Greedy)", "Brute Force"]
for i, h in enumerate(headers):
    add_shaded_cell(algo_tbl.cell(0, i), h, size=11)

algo_data = [
    ["Time Complexity", "O(N squared)", "O(N!)"],
    ["Optimality", "May miss global optimum", "Guaranteed optimal"],
    ["Scalability", "Handles large inputs", "Infeasible beyond ~10-15 spots"],
]
for r, row_data in enumerate(algo_data, 1):
    for c, val in enumerate(row_data):
        algo_tbl.cell(r, c).text = val
        for p in algo_tbl.cell(r, c).paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 2.0
            for run in p.runs:
                run.font.size     = Pt(11)
                run.font.name     = FONT_NAME
                run.font.color.rgb = BLACK

doc.add_paragraph()

q5a_code = (
    "# Heuristic: greedy scoring\n"
    "for spot in available:\n"
    "    dist = self.get_dist(current_position, (spot['lat'], spot['lon']))\n"
    "    if (time_used + dist + 2 <= max_time) and (budget_used + spot['fee'] <= max_budget):\n"
    "        tag_matches = len(set(user_tags) & set(spot['tags']))\n"
    "        score = (tag_matches + 1) / (dist + 0.5)\n"
    "        if score > best_score:\n"
    "            best_score = score\n"
    "            best_spot = spot"
)
add_code_block(doc, q5a_code, "Code Snippet \u2014 Heuristic Scoring (city_route_q5a.py)")

doc.add_heading("Discussion", level=3)
add_apa_paragraph(
    doc,
    "The heuristic runs in polynomial time O(N squared) and scales well to large inputs, but may "
    "not find the global optimum due to its greedy nature. Local decisions may not lead to "
    "the best overall path. The brute force approach guarantees finding the optimal solution "
    "by evaluating all N! permutations, but becomes computationally infeasible beyond approximately "
    "10-15 spots. For the given dataset of 5 Kathmandu tourist spots, both approaches run quickly, "
    "and the accuracy comparison shows how close the heuristic gets to the optimal solution.",
    indent=True,
)
add_image_placeholder(
    doc,
    "Figure 12. GUI screenshot of Tourist Planner \u2014 Copper / Carbon theme showing comparison",
)

# %% Part B --
doc.add_heading("Part B: Multi-threaded Weather Data Collector", level=2)

doc.add_heading("Problem Statement", level=3)
add_apa_paragraph(
    doc,
    "Real-time weather data is collected for multiple Nepali cities using the WeatherAPI. "
    "Sequential (one-by-one) fetching is compared against parallel (multi-threaded) fetching, "
    "and the latency difference is visualised.",
    indent=True,
)

doc.add_heading("Approach", level=3)
add_apa_paragraph(
    doc,
    "In the sequential approach, the program loops through cities one at a time, waiting for "
    "each API response. In the parallel approach, one thread per city is launched using "
    "threading.Thread, all executing concurrently. The parallel approach is faster because API "
    "calls are I/O-bound; while one thread waits for a network response, others can proceed. "
    "A threading.Lock ensures thread-safe GUI updates.",
    indent=True,
)
add_apa_paragraph(
    doc,
    "Cities: Kathmandu, Pokhara, Biratnagar, Nepalgunj, Dhangadhi.",
    indent=True,
)

q5b_code = (
    "# Parallel benchmark\n"
    "threads = [\n"
    "    threading.Thread(target=self.fetch_city_worker, args=(city,))\n"
    "    for city in CITIES\n"
    "]\n"
    "for t in threads:\n"
    "    t.start()\n"
    "for t in threads:\n"
    "    t.join()"
)
add_code_block(doc, q5b_code, "Code Snippet \u2014 Parallel Threading (live_forecast_q5b.py)")
add_image_placeholder(
    doc,
    "Figure 13. GUI screenshot of Weather Collector \u2014 Berry / Charcoal theme with latency chart",
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  QUESTION 6  --  RescueRoute
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Question 6 \u2014 RescueRoute Network Optimization", level=1)

add_apa_paragraph(
    doc,
    "The RescueRoute system models Nepal's rescue base network as a weighted graph. "
    "Two key problems are solved: finding the safest path (maximising cumulative safety "
    "probability) and finding the maximum throughput (maximum flow of rescue trucks).",
    indent=True,
)

# %% Part B  Safest Path --
doc.add_heading("Part B (6.2b): Safest Path Finder \u2014 Dijkstra", level=2)

doc.add_heading("Problem Statement", level=3)
add_apa_paragraph(
    doc,
    "Given a weighted graph where edge weights represent the probability of safely "
    "traversing a road segment (0-1), the safest path from a chosen source to "
    "every other node must be found.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=3)
add_apa_paragraph(
    doc,
    "Dijkstra's algorithm is used with a log-probability transformation. Each probability p "
    "is transformed into distance = -log(p). Dijkstra's shortest-path algorithm is run on the "
    "transformed graph, and the accumulated distance is converted back to cumulative safety "
    "probability via exp(-distance). Maximising the product P1 x P2 x ... is equivalent to "
    "minimising -log(P1) - log(P2) - ..., which is an additive shortest-path problem.",
    indent=True,
)
add_apa_paragraph(
    doc,
    "Graph Nodes: KTM, JA, JB, PH, BS (Nepali rescue bases).",
    indent=True,
)

# Graph table
add_apa_paragraph(doc, "Table: Graph Edge Weights (Safety Probabilities)", bold=True, italic=True)
graph_tbl = doc.add_table(rows=6, cols=3)
graph_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
graph_tbl.style = "Table Grid"
add_shaded_cell(graph_tbl.cell(0, 0), "From",               size=11)
add_shaded_cell(graph_tbl.cell(0, 1), "To",                 size=11)
add_shaded_cell(graph_tbl.cell(0, 2), "Safety Probability",  size=11)

edges_data = [
    ("KTM", "JA", "0.90"),
    ("KTM", "JB", "0.80"),
    ("JA",  "PH", "0.95"),
    ("JA",  "BS", "0.70"),
    ("JB",  "BS", "0.90"),
]
for r, (f, t, prob) in enumerate(edges_data, 1):
    graph_tbl.cell(r, 0).text = f
    graph_tbl.cell(r, 1).text = t
    graph_tbl.cell(r, 2).text = prob
    for cell in graph_tbl.rows[r].cells:
        for para in cell.paragraphs:
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.line_spacing = 2.0
            for run in para.runs:
                run.font.name     = FONT_NAME
                run.font.color.rgb = BLACK

doc.add_paragraph()

add_complexity_table(
    doc,
    "O((V + E) log V) \u2014 priority-queue based Dijkstra",
    "O(V + E)",
)

q6b_code = (
    "def safest_path(adj_list, origin):\n"
    "    log_dist = {node: float(\"inf\") for node in adj_list}\n"
    "    log_dist[origin] = 0.0\n"
    "    predecessor = {}\n"
    "    priority_queue = [(0.0, origin)]\n"
    "\n"
    "    while priority_queue:\n"
    "        current_dist, current_node = heapq.heappop(priority_queue)\n"
    "        for neighbour, prob in adj_list[current_node]:\n"
    "            edge_weight = -math.log(prob)\n"
    "            tentative = current_dist + edge_weight\n"
    "            if tentative < log_dist[neighbour]:\n"
    "                log_dist[neighbour] = tentative\n"
    "                predecessor[neighbour] = current_node\n"
    "                heapq.heappush(priority_queue, (tentative, neighbour))\n"
    "\n"
    "    safety_map = {node: math.exp(-log_dist[node]) for node in log_dist}\n"
    "    return safety_map, predecessor"
)
add_code_block(doc, q6b_code, "Code Snippet \u2014 Dijkstra with Log Transform (safe_route_q6b.py)")
add_image_placeholder(
    doc,
    "Figure 14. GUI screenshot of RescueRoute Safest Path \u2014 Pine / Frost theme",
)

# %% Part C  Max Flow --
doc.add_heading("Part C (6.3c): Max Flow Throughput \u2014 Edmonds-Karp", level=2)

doc.add_heading("Problem Statement", level=3)
add_apa_paragraph(
    doc,
    "The maximum number of rescue trucks that can be routed per hour from "
    "a source base to a destination base must be determined, respecting road-segment capacities.",
    indent=True,
)

doc.add_heading("Approach and Algorithm", level=3)
add_apa_paragraph(
    doc,
    "The Edmonds-Karp algorithm (BFS-based Ford-Fulkerson) is used. A residual graph is built "
    "from the capacity matrix. The algorithm repeatedly uses BFS to find a shortest augmenting "
    "path (source to sink) in the residual graph, computes the bottleneck (minimum residual capacity), "
    "and updates residual capacities. When no augmenting path exists, the accumulated flow is the "
    "maximum flow.",
    indent=True,
)

# Capacity table
add_apa_paragraph(doc, "Table: Road Segment Capacities", bold=True, italic=True)
cap_tbl = doc.add_table(rows=6, cols=3)
cap_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
cap_tbl.style = "Table Grid"
add_shaded_cell(cap_tbl.cell(0, 0), "From",                   size=11)
add_shaded_cell(cap_tbl.cell(0, 1), "To",                     size=11)
add_shaded_cell(cap_tbl.cell(0, 2), "Capacity (trucks/hr)",    size=11)

cap_data = [
    ("KTM", "JA", "10"),
    ("KTM", "JB", "15"),
    ("JA",  "PH", "8"),
    ("JA",  "BS", "5"),
    ("JB",  "BS", "12"),
]
for r, (f, t, c) in enumerate(cap_data, 1):
    cap_tbl.cell(r, 0).text = f
    cap_tbl.cell(r, 1).text = t
    cap_tbl.cell(r, 2).text = c
    for cell in cap_tbl.rows[r].cells:
        for para in cell.paragraphs:
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.line_spacing = 2.0
            for run in para.runs:
                run.font.name     = FONT_NAME
                run.font.color.rgb = BLACK

doc.add_paragraph()

add_complexity_table(
    doc,
    "O(V x E\u00b2) \u2014 Edmonds-Karp guarantee",
    "O(V\u00b2) \u2014 residual adjacency dictionary",
)

q6c_code = (
    "def edmonds_karp(cap, source, sink):\n"
    "    residual = {node: dict(edges) for node, edges in cap.items()}\n"
    "    total_flow = 0\n"
    "\n"
    "    while True:\n"
    "        predecessor = {}\n"
    "        if not bfs_augmenting(residual, source, sink, predecessor):\n"
    "            break\n"
    "\n"
    "        bottleneck = float(\"inf\")\n"
    "        node = sink\n"
    "        while node != source:\n"
    "            bottleneck = min(bottleneck, residual[predecessor[node]][node])\n"
    "            node = predecessor[node]\n"
    "\n"
    "        node = sink\n"
    "        while node != source:\n"
    "            parent = predecessor[node]\n"
    "            residual[parent][node] -= bottleneck\n"
    "            residual[node][parent] = residual.get(node, {}).get(parent, 0) + bottleneck\n"
    "            node = parent\n"
    "        total_flow += bottleneck\n"
    "\n"
    "    return total_flow"
)
add_code_block(doc, q6c_code, "Code Snippet \u2014 Edmonds-Karp Algorithm (network_flow_q6c.py)")
add_image_placeholder(
    doc,
    "Figure 15. GUI screenshot of RescueRoute Throughput \u2014 Graphite / Tangerine theme",
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  Conclusion
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("Conclusion", level=1)

add_apa_paragraph(
    doc,
    "This coursework demonstrates the practical application of fundamental data structures "
    "and algorithms to real-world problems in the context of Nepal. The following key concepts "
    "were implemented and tested:",
    indent=True,
)

# Summary table
add_apa_paragraph(doc, "Table: Summary of Questions and Key Takeaways", bold=True, italic=True)
conclusions = [
    ("Collinear Points (Q1A)",       "HashMap-based slope grouping achieves O(n\u00b2) for finding maximum collinear points."),
    ("Keyword Segmentation (Q1B)",   "Backtracking with memoisation efficiently enumerates all valid segmentations."),
    ("Binary Tree Max Path (Q2)",    "Post-order DFS with Kadane-style tracking finds optimal paths in O(n)."),
    ("Stock Trading DP (Q3)",        "Dynamic programming with K-transaction limit optimises agricultural trading profits."),
    ("Smart Grid Allocation (Q4)",   "Greedy cost-minimisation allocates energy sources to districts under constraints."),
    ("Tourist Optimizer (Q5A)",      "Heuristic vs brute-force comparison highlights the accuracy-performance tradeoff."),
    ("Weather Collector (Q5B)",      "Multi-threading demonstrates significant speedup for I/O-bound operations."),
    ("Safest Path (Q6B)",            "Dijkstra with log-probability transformation finds maximum-safety paths."),
    ("Max Flow (Q6C)",               "Edmonds-Karp BFS-based algorithm computes maximum rescue truck throughput."),
]

conc_tbl = doc.add_table(rows=len(conclusions) + 1, cols=2)
conc_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
conc_tbl.style     = "Table Grid"
add_shaded_cell(conc_tbl.cell(0, 0), "Question / Topic", size=11)
add_shaded_cell(conc_tbl.cell(0, 1), "Key Takeaway",     size=11)

for r, (topic, takeaway) in enumerate(conclusions, 1):
    conc_tbl.cell(r, 0).text = topic
    conc_tbl.cell(r, 1).text = takeaway
    for cell in conc_tbl.rows[r].cells:
        for p in cell.paragraphs:
            p.paragraph_format.line_spacing = 2.0
            for run in p.runs:
                run.font.size     = Pt(11)
                run.font.name     = FONT_NAME
                run.font.color.rgb = BLACK

doc.add_paragraph()

add_apa_paragraph(
    doc,
    "All solutions were implemented in Python 3 with Tkinter for GUI interfaces. "
    "Each program features type hints, comprehensive docstrings, inline comments, "
    "and complexity analysis. The GUI applications use distinct visual themes "
    "\u2014 including Charcoal / Emerald, Midnight Blue / Silver, Forest Green / Cream, "
    "Teal / Slate, Indigo / Peach, Copper / Carbon, Berry / Charcoal, "
    "Pine / Frost, and Graphite / Tangerine palettes \u2014 to provide "
    "unique, professional user interfaces for every question.",
    indent=True,
)

doc.add_page_break()


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  References  (APA 7)
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.add_heading("References", level=1)

references = [
    "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4th ed.). MIT Press.",
    "Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1(1), 269-271.",
    "Edmonds, J., & Karp, R. M. (1972). Theoretical improvements in algorithmic efficiency for network flow problems. Journal of the ACM, 19(2), 248-264.",
    "Ford, L. R., & Fulkerson, D. R. (1956). Maximal flow through a network. Canadian Journal of Mathematics, 8, 399-404.",
    "Goodrich, M. T., & Tamassia, R. (2014). Data structures and algorithms in Python. John Wiley & Sons.",
    "Python Software Foundation. (2024). Python 3.12 documentation. https://docs.python.org/3/",
    "WeatherAPI. (2024). Weather API documentation. https://www.weatherapi.com/docs/",
]

for ref in references:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.left_indent       = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)     # hanging indent (APA 7)
    run = p.add_run(ref)
    run.font.name     = FONT_NAME
    run.font.size     = FONT_SIZE
    run.font.color.rgb = BLACK


# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
#  Save the Document
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

doc.save(OUTPUT_PATH)

print("\n Report generated successfully!")
print(" Location:", OUTPUT_PATH)
print("\nFormatting: APA 7th Edition")
print("  Font: Times New Roman, 12pt")
print("  Color: All black")
print("  Spacing: Double-spaced")
print("  Margins: 1 inch all sides")
print("  Headings: APA Levels 1-3 (all black)")
print("  References: Hanging indent")
