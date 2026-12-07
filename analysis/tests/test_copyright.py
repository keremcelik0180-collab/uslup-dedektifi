from datetime import date

import pytest

from uslup.copyright import is_public_domain, public_domain_from


@pytest.mark.parametrize("death, first_free", [(1956, 2027), (1955, 2026), (1888, 1959), (1974, 2045)])
def test_public_domain_from(death, first_free):
    assert public_domain_from(death) == first_free


def test_boundary_around_application_date():
    # Reşat Nuri (1956): başvurudan önce telifli, 1 Ocak 2027'de serbest.
    assert not is_public_domain(1956, date(2026, 12, 31))
    assert is_public_domain(1956, date(2027, 1, 1))


def test_recent_death_is_protected():
    assert not is_public_domain(1974, date(2027, 1, 4))
