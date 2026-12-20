import numpy as np
from collections import Counter

def gini(labels):
    count = Counter(labels)
    total = len(labels)
    return 1 - sum((c / total) ** 2 for c in count.values())

def weighted_gini(left, right):
    n = len(left) + len(right)
    return (len(left) / n) * gini(left) + (len(right) / n) * gini(right)

def threshold(values, labels):
    best_score, best_value = float("inf"), None
    uniq = sorted(set(values))
    for a, b in zip(uniq, uniq[1:]):
        thr = (a + b) / 2
        left = [l for v, l in zip(values, labels) if v <= thr]
        right = [l for v, l in zip(values, labels) if v > thr]
        score = weighted_gini(left, right)
        if score < best_score:
            best_score, best_value = score, thr
    return best_value, best_score

def best_split(X, y):
    best_feature, best_thr, best_score = None, None, float("inf")
    for j in range(len(X[0])):
        column = [row[j] for row in X]
        thr, score = threshold(column, y)
        if score < best_score:
            best_score, best_thr, best_feature = score, thr, j
    return best_score, best_thr, best_feature

def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold.
    """
    _, best_thr, best_feature = best_split(X, y)
    return [best_feature, best_thr]