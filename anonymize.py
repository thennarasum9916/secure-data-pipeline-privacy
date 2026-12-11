import hashlib
import hmac

def pseudonymize_and_generalize(df, secret):
    """
    Create keyed customer tokens and age bands.
    This is pseudonymization, not guaranteed anonymization.
    Keep the secret outside source code and never commit it.
    """
    if not secret:
        raise ValueError("A non-empty pseudonymization secret is required")

    protected = df.copy()
    protected["customer_token"] = protected["customer_id"].map(
        lambda value: hmac.new(
            secret.encode("utf-8"),
            str(value).encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
    )
    lower = ((protected["age"] // 10) * 10).astype(int)
    protected["age_group"] = lower.astype(str) + "-" + (lower + 9).astype(str)

    # Direct identifiers are excluded from this analytical output.
    return protected[
        ["customer_token", "age_group", "city", "purchase_amount"]
    ].copy()
