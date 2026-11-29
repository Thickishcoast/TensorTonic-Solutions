def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    top_k = set(recommended[:k])
    relevant = set(relevant)

    y = sum(items in relevant for items in top_k)

    precision = y / k
    recall = y / len(relevant)

    return [precision , recall]
        