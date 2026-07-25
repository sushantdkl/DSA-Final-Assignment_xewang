# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __
#
#   Q1-B  ::  Demo 3
#   Unsegmentable Query  (Edge Case)
#
#   Objective ::
#       Illustrate what happens when no complete split exists.
#       'everesthikingtrail' contains 'trail' which is NOT
#       in the dictionary, so no valid decomposition works.
#
#   Technique ::
#       Identical backtracking + memoisation logic.  Every
#       prefix attempt dead-ends without reaching the empty
#       string base case, producing an empty result list.
#
#   Complexity ::
#       Runtime  :  O(n * m)   all prefixes tried, none succeed
#       Memory   :  O(n)       memo stores empty lists only
#
# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __



def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    Try to split *user_query* into dictionary words.
    Returns [] when no full segmentation exists.

    Parameters
    ----------
    user_query : str
        Search query to decompose.
    dictionary : list[str]
        Available marketing keywords.

    Returns
    -------
    list[str]
        Valid segmentations (empty when none found).
    """

    word_set = set(dictionary)
    memo = {}


    def backtrack(remaining: str) -> list[str]:
        """Attempt prefix matches; returns [] when stuck."""

        if remaining in memo:
            return memo[remaining]

        if remaining == "":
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



# :: run :: 'trail' absent from dict => result is [] ::

user_query = "everesthikingtrail"
marketing_keywords_dictionary = ["everest", "hiking", "trek"]

print(keyword_segmentation(user_query, marketing_keywords_dictionary))
