import numpy as np

def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    """
    Returns one predicted label for each test row.
    """
    X_train_arr=np.array(X_train,dtype=np.float64)
    X_test_arr=np.array(X_test)
    y_train_arr=np.array(y_train)
    classes=np.unique(y_train_arr)
    K = len(classes)
    D = X_train_arr.shape[1]

    priors = np.empty(K)        # shape (K,)
    means  = np.empty((K, D))   # shape (K, D)
    eps = 1e-9 * X_train_arr.var(axis=0).max()   # sklearn-style smoothing
    if eps == 0:
        eps = 1e-9
    vars_  = np.empty((K, D))   # shape (K, D)
    for i, c in enumerate(classes):
      
      X_c = X_train_arr[y_train_arr == c]
      priors[i] = len(X_c) / len(X_train)
      means[i]  = X_c.mean(axis=0)
      vars_[i]  = X_c.var(axis=0) + eps
    predictions=[]
    for test in X_test_arr:
        scores=np.empty(K)
        for i in range(K):
            log_prior = np.log(priors[i])
            log_lik = (-0.5 * np.log(2 * np.pi * vars_[i])
                       - (test - means[i]) ** 2 / (2 * vars_[i]))   # shape (D,)
            scores[i] = log_prior + log_lik.sum()
        predictions.append(classes[np.argmax(scores)])

    return np.array(predictions).tolist()
        
