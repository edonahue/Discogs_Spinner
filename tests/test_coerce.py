from __future__ import annotations

import pytest

from discogs_player.ui.utils.coerce import as_int, as_optional_int
from discogs_player.use_cases._coerce import to_int, to_optional_int


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_a_number_json_allows_but_int_refuses_is_no_number(value: float) -> None:
    assert to_optional_int(value) is None
    assert to_int(value, default=7) == 7


def test_whole_floats_still_count() -> None:
    assert to_optional_int(249504.0) == 249504
    assert to_optional_int(2.5) is None
    assert to_int(2.5) == 2


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_the_widgets_take_such_a_number_as_missing_too(value: float) -> None:
    assert as_optional_int(value) is None
    assert as_int(value, default=7) == 7


def test_the_widgets_still_cut_off_what_follows_the_point() -> None:
    assert as_optional_int(2.5) == 2
    assert as_int(2.5) == 2
