from ..src.primes import is_prime


def test_is_prime():
    assert is_prime(2)
    assert is_prime(13)
    assert not is_prime(1)
    assert not is_prime(9)
    assert not is_prime(0)
