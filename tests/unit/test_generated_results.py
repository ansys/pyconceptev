# Copyright (C) 2023 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Exercise solver result models through the generated HTTP client."""

import httpx
import pytest

from ansys.conceptev.core.generated import AuthenticatedClient
from ansys.conceptev.core.generated.api.concept_v2 import get_job_file_converted
from ansys.conceptev.core.generated.models import (
    DriveCycleSolved,
    DynamicRequirementSolved,
    SolvedWheel,
    StaticRequirementSolved,
)
from ansys.conceptev.core.generated.types import UNSET


@pytest.fixture
def converted_results():
    wheel = {
        "name": "Front wheel",
        "solved_component_type": "wheel",
        "in_powers": [120.0],
        "out_powers": [100.0],
        "losses": [20.0],
        "losses_ratio": [1.0 / 6.0],
        "speeds": [10.0],
        "in_torques": [12.0],
        "out_torques": [10.0],
    }
    common = {
        "feasible": True,
        "solved_components": [wheel],
        "components_mass": 125.0,
        "components_cost": None,
        "future_result": {"value": 42.0},
    }
    static_requirement = {
        "speed": 10.0,
        "total_tractive_torque": 12.0,
        "acceleration": 0.1,
        "aero_force": 1.0,
        "mass_force": 2.0,
        "rolling_resistance_force": 3.0,
        "total_force": 6.0,
        "total_tractive_power": 120.0,
        "voltage_oc": 400.0,
        "wheel": {"rolling_radius": 0.35},
    }
    return [
        {
            **common,
            "requirement_solved_type": "static",
            "requirement": static_requirement,
            "traction_limit": None,
            "capability_curve": None,
        },
        {
            **common,
            "requirement_solved_type": "dynamic",
            "time": [0.0],
            "distance": [0.0],
            "requirement": {
                "base_speed": 0.0,
                "end_time": 10.0,
                "end_distance": 100.0,
                "points": [],
                "voltage_oc": 400.0,
            },
            "requirements": [static_requirement],
            "traction_limits": [None],
            "capability_curve": None,
            "vehicle_range": None,
        },
        {
            **common,
            "requirement_solved_type": "drive_cycle",
            "time": [0.0],
            "distance": [0.0],
            "drive_cycle_requirement": {"drive_cycle": {"name": "Test cycle", "points": []}},
            "torques_achieved": [10.0],
            "torques_drive_cycle": [12.0],
            "efficiency": 0.85,
        },
    ]


def _assert_results(results, payload):
    assert [type(result) for result in results] == [
        StaticRequirementSolved,
        DynamicRequirementSolved,
        DriveCycleSolved,
    ]
    for result, original in zip(results, payload):
        assert result.components_mass == 125.0
        assert result.components_cost is None
        assert isinstance(result.solved_components[0], SolvedWheel)
        assert result.solved_components[0].out_torques == [10.0]
        assert result.additional_properties == {"future_result": {"value": 42.0}}
        serialized = result.to_dict()
        for key, value in original.items():
            if key not in {
                "solved_components",
                "requirement",
                "requirements",
                "drive_cycle_requirement",
            }:
                assert serialized[key] == value
        assert type(result).from_dict(serialized).to_dict() == serialized
    assert results[0].requirement.wheel.rolling_radius == 0.35
    assert results[1].vehicle_range is None
    assert results[1].efficiency is UNSET
    assert results[2].efficiency == 0.85


def test_converted_results_sync(converted_results):
    def handle(request):
        assert request.url.path == "/v2/concept/concept/job/job/files/result:converted"
        return httpx.Response(200, json=converted_results)

    client = AuthenticatedClient(
        base_url="https://conceptev.test",
        token="test-token",
        httpx_args={"transport": httpx.MockTransport(handle)},
    )
    with client:
        response = get_job_file_converted.sync_detailed("concept", "job", "result", client=client)

    assert response.status_code == 200
    _assert_results(response.parsed, converted_results)


@pytest.mark.asyncio
async def test_converted_results_async(converted_results):
    client = AuthenticatedClient(
        base_url="https://conceptev.test",
        token="test-token",
        httpx_args={
            "transport": httpx.MockTransport(
                lambda request: httpx.Response(200, json=converted_results)
            )
        },
    )
    async with client:
        results = await get_job_file_converted.asyncio("concept", "job", "result", client=client)

    _assert_results(results, converted_results)
