from __future__ import annotations

from collections.abc import Mapping
import datetime
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="JobErrorListItem")


@_attrs_define
class JobErrorListItem:
    """Item in list of failed jobs."""

    job_id: str
    job_name: str
    created_at: datetime.datetime
    log_size_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = self.job_id

        job_name = self.job_name

        created_at = self.created_at.isoformat()

        log_size_bytes = self.log_size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "job_id": job_id,
                "job_name": job_name,
                "created_at": created_at,
                "log_size_bytes": log_size_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        job_id = d.pop("job_id")

        job_name = d.pop("job_name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        log_size_bytes = d.pop("log_size_bytes")

        job_error_list_item = cls(
            job_id=job_id,
            job_name=job_name,
            created_at=created_at,
            log_size_bytes=log_size_bytes,
        )

        job_error_list_item.additional_properties = d
        return job_error_list_item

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
