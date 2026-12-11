import numpy as np

def private_sum(values, epsilon, sensitivity, random_state=None):
    """
    Educational Laplace-mechanism example for a bounded aggregate.
    Clip contributions before calling this function.

    This demo does NOT provide privacy-budget accounting, delta handling,
    or a production privacy guarantee. Use a vetted DP library and review
    the threat model for real deployments.
    """
    if epsilon <= 0:
        raise ValueError("epsilon must be greater than zero")
    if sensitivity < 0:
        raise ValueError("sensitivity cannot be negative")
    rng = np.random.default_rng(random_state)
    true_sum = float(np.sum(values))
    scale = sensitivity / epsilon
    return true_sum + float(rng.laplace(0.0, scale))
