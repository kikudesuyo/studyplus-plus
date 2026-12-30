from datetime import datetime

import pytest
import pytz

from api.handler.weekly_study_battle_handler import current_battle_start

JST = pytz.timezone("Asia/Tokyo")


@pytest.mark.parametrize(
    "now, expected",
    [
        ((2025, 6, 16, 3, 59), (2025, 6, 9, 4)),
        ((2025, 6, 16, 4, 0), (2025, 6, 16, 4)),
        ((2025, 6, 16, 8, 30), (2025, 6, 16, 4)),
        ((2025, 6, 22, 23, 0), (2025, 6, 16, 4)),
    ],
)
def test_current_battle_start(now, expected):
    assert current_battle_start(JST.localize(datetime(*now))) == JST.localize(
        datetime(*expected)
    )
