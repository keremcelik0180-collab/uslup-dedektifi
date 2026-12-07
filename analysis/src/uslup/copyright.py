"""Kamu malı (telif süresi dolmuş) kontrolü.

FSEK md. 27: Eser sahibinin hakları, ölümünü izleyen yılın başından itibaren 70 yıl sürer.
Örnek: 1956'da ölen yazarın eserleri 1957–2026 boyunca korunur, 1 Ocak 2027'de kamu malı olur.

Bu modül yalnız yazarın ölüm yılına bakar. Çeviri, sadeleştirme veya modern bir yayıncının
düzenlemesi gibi işlenme eserlerin ayrı hakları olabilir; bunlar works.csv'deki
`sadeleştirilmiş` ve `lisans` alanlarıyla ayrıca denetlenir.
"""

from __future__ import annotations

from datetime import date

PROTECTION_YEARS = 70


def public_domain_from(death_year: int) -> int:
    """Eserin kamu malı olduğu ilk takvim yılı."""
    return death_year + PROTECTION_YEARS + 1


def is_public_domain(death_year: int, on: date) -> bool:
    """Ölüm yılı `death_year` olan yazarın eserleri `on` tarihinde kamu malı mı?"""
    return on.year >= public_domain_from(death_year)
