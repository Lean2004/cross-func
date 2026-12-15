import pytest

from bankAccount import bankAccount


def test_standard_withdrawal():
    account = bankAccount("Alice", 100)
    account.withdraw(30)

    assert account.getBalance() == 70


def test_withdrawal_overdraw_is_rejected():
    account = bankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(150)

    assert account.getBalance() == 100


def test_negative_withdrawal_is_rejected():
    account = bankAccount("Alice", 100)

    with pytest.raises(ValueError):
        account.withdraw(-50)

    assert account.getBalance() == 100