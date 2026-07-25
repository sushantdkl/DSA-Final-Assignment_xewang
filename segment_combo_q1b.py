# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __
#
#   Q1-B  ::  Demo 2
#   Overlapping / Compound Keywords
#
#   Objective ::
#       Show segmentation when the dictionary contains
#       compound words that overlap with simpler entries.
#       'visitkathmandunepal' has both 'visitkathmandu'
#       and 'kathmandunepal', producing several valid splits.
#
#   Technique ::
#       Same backtracking + memoisation approach as demo 1.
#
#   Complexity ::
#       Runtime  :  O(n * m * k)
#       Memory   :  O(n * k)
#
# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __



def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    List every way to partition *user_query* into *dictionary* words.

    Parameters
    ----------
    user_query : str
        Concatenated marketing search text.
    dictionary : list[str]
        Approved keyword tokens.

    Returns
    -------
    list[str]
        Each valid segmentation as a space-joined string.
    """

    word_set = set(dictionary)              # constant-time membership
    memo = {}                               # overlapping sub-problems


    def backtrack(remaining: str) -> list[str]:
        """Recursive prefix-matching decomposition."""

        if remaining in memo:
            return memo[remaining]

        if remaining == "":                 # successful endpoint
            return [""]

        segmentations = []

        for word in word_set:
            if remaining.startswith(word):
                suffix      = remaining[len(word):]
                sub_results = backtrack(suffix)

                for segment in sub_results:
                    if segment:
                        segmentations.append(word + " " + segment)
                    else:
                        segmentations.append(word)

        memo[remaining] = segmentations
        return segmentations


    return backtrack(user_query)



# :: run :: multiple splits from compound words ::

user_query = "visitkathmandunepal"
marketing_keywords_dictionary = [
    "visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"
]

print(keyword_segmentation(user_query, marketing_keywords_dictionary))
