import copy
import os
import tempfile

import pytest

# Keep tests away from the repository: local SQLite goes to a temp folder.
_TMP = tempfile.mkdtemp(prefix="splash-tests-")
os.environ.setdefault("SPLASH_SQLITE_PATH", os.path.join(_TMP, "test.db"))

from splash_app.demo import DEMO_ANSWERS  # noqa: E402
from splash_calc import Params  # noqa: E402

REFERENCE_POOL: dict = {
    "q0_consent": True,
    "q1_name": "Beispielbad Förde",
    "q1_city": "Flensburg",
    "q1_postcode": "24937",
    "q1_role": "technical",
    "q1_pool_type": "indoor",
    "q1_legal_form": "municipal_company",
    "q2_year_built": 1978,
    "q2_year_renov": 2009,
    "q3_basins": [
        {"type": "lap", "length_m": 25.0, "width_m": 12.5, "depth_min_m": 1.8, "depth_max_m": 2.0,
         "setpoint_c": 27.0, "volume_known_m3": None},
        {"type": "teaching", "length_m": 12.5, "width_m": 8.0, "depth_min_m": 0.9, "depth_max_m": 1.3,
         "setpoint_c": 30.0, "volume_known_m3": None},
        {"type": "children", "length_m": 8.0, "width_m": 5.0, "depth_min_m": 0.3, "depth_max_m": 0.5,
         "setpoint_c": 32.0, "volume_known_m3": None},
    ],
    "q3_hall_area": 1100.0,
    "q3_auto_temp": "yes",
    "q4_season": {"year_round": True},
    "q4_days": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"],
    "q4_hours": {"weekday": ["06:30", "21:00"], "weekend": ["08:00", "18:00"]},
    "q4_visitors_weekday": 380,
    "q4_visitors_weekend": 520,
    "q5_temp_change": "lowered",
    "q6_air_setpoint": 30.0,
    "q6_humidity": "auto",
    "q6_ventilation": "mech_no_hr",
    "q7_sources": ["gas"],
    "q7_main_source": "gas",
    "q7_main_capacity_kw": 450.0,
    "q8_consumption": {
        "gas": {"value": 640000.0, "unit": "kwh"},
        "electricity": {"value": 190000.0, "unit": "kwh"},
    },
    "q9_programme": "no",
    "q9b_equipment": ["pv"],
    "q9b_status": "planned",
    "q10_willing": 3,
    "q11_change": "1",
    "q11_hold": "8",
}

DEMO_ANSWERS.clear()
DEMO_ANSWERS.update(REFERENCE_POOL)


@pytest.fixture
def answers():
    return copy.deepcopy(DEMO_ANSWERS)


@pytest.fixture
def params():
    return Params.load()
