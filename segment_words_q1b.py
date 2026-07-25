# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __
#
#   Q1-B  ::  Demo 1
#   Marketing Keyword Segmentation
#
#   Objective ::
#       Accept a concatenated marketing query and a list
#       of approved dictionary keywords.  Enumerate every
#       valid decomposition of the query string.
#
#   Technique ::
#       Recursive backtracking with memoisation.  At each
#       cursor position try every dictionary word as prefix;
#       on match, recurse into the remaining tail.  Memo
#       dict caches shared suffixes.
#
#   Complexity ::
#       Runtime  :  O(n * m * k)   n=query  m=dict  k=results
#       Memory   :  O(n * k)       memo table per suffix
#
# __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __ __



def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    Break a concatenated query into every valid keyword sequence.

    Parameters
    ----------
    user_query : str
        The unsegmented search phrase.
    dictionary : list[str]
        Recognised marketing tokens.

    Returns
    -------
    list[str]
        All valid segmentations separated by spaces.
    """

    word_set = set(dictionary)              # O(1) membership lookup
    memo = {}                               # suffix → list of splits


    def backtrack(remaining: str) -> list[str]:
        """Try each word as a leading prefix of *remaining*."""

        if remaining in memo:               # already solved?
            return memo[remaining]

        if remaining == "":                 # everything consumed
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

        memo[remaining] = segmentations     # cache result
        return segmentations


    return backtrack(user_query)



# :: run :: two valid splits expected ::

user_query = "nepaltrekkingguide"
marketing_keywords_dictionary = ["nepal", "trekking", "guide", "nepaltrekking"]

print(keyword_segmentation(user_query, marketing_keywords_dictionary))
