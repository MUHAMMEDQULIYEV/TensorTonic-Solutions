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
    for thr in sorted(set(values)):
        left, right = [], []
        for v, b in zip(values, labels):
            if v <=thr:
                left.append(b)
            else:
                right.append(b)
        if not left or not right:
            continue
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

def build_tree(X, y, depth, max_depth, min_samples):
    majority = Counter(y).most_common(1)[0][0]

    # stopping conditions -> leaf
    if len(set(y)) == 1 or depth >= max_depth or len(y) < min_samples:
        return {"leaf": majority}

    score, thr, j = best_split(X, y)
    if j is None:                        # no valid split
        return {"leaf": majority}

    left_X, left_y, right_X, right_y = [], [], [], []
    for row, label in zip(X, y):
        if row[j] <=thr:
            left_X.append(row); left_y.append(label)
        else:
            right_X.append(row); right_y.append(label)

    return {
        "feature": j,
        "thr": thr,
        "left":  build_tree(left_X, left_y, depth + 1, max_depth, min_samples),
        "right": build_tree(right_X, right_y, depth + 1, max_depth, min_samples),
    }

def predict_one(tree, x):
    while "leaf" not in tree:
        if x[tree["feature"]] <=tree["thr"]:
            tree = tree["left"]
        else:
            tree = tree["right"]
    return tree["leaf"]

def cart_classify(X_train: list, y_train: list, X_test: list,
                  max_depth: int = 5, min_samples: int = 2) -> list:
    """
    Returns one predicted class label per test row.
    """
    # accept lists or numpy arrays
    X_train = np.asarray(X_train).tolist()
    y_train = np.asarray(y_train).tolist()
    X_test = np.asarray(X_test).tolist()

    tree = build_tree(X_train, y_train, 0, max_depth, min_samples)
    return [predict_one(tree, x) for x in X_test]