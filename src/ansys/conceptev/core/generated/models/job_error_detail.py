from __future__ import annotations

from collections.abc import Mapping
import datetime
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JobErrorDetail")


@_attrs_define
class JobErrorDetail:
    """Detailed information about a failed job."""

    job_id: str
    job_name: str
    created_at: datetime.datetime
    log_size_bytes: int
    has_input: bool
    input_size_bytes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = self.job_id

        job_name = self.job_name

        created_at = self.created_at.isoformat()

        log_size_bytes = self.log_size_bytes

        has_input = self.has_input

        input_size_bytes: int | None | Unset
        if isinstance(self.input_size_bytes, Unset):
            input_size_bytes = UNSET
        else:
            input_size_bytes = self.input_size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "job_id": job_id,
                "job_name": job_name,
                "created_at": created_at,
                "log_size_bytes": log_size_bytes,
                "has_input": has_input,
            }
        )
        if input_size_bytes is not UNSET:
            field_dict["input_size_bytes"] = input_size_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        job_id = d.pop("job_id")

        job_name = d.pop("job_name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        log_size_bytes = d.pop("log_size_bytes")

        has_input = d.pop("has_input")

        def _parse_input_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        input_size_bytes = _parse_input_size_bytes(d.pop("input_size_bytes", UNSET))

        job_error_detail = cls(
            job_id=job_id,
            job_name=job_name,
            created_at=created_at,
            log_size_bytes=log_size_bytes,
            has_input=has_input,
            input_size_bytes=input_size_bytes,
        )

        job_error_detail.additional_properties = d
        return job_error_detail

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
