from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_snapshot_fidelity import DevboxSnapshotFidelity
from ..models.devbox_snapshot_status import DevboxSnapshotStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevboxSnapshot")


@_attrs_define
class DevboxSnapshot:
    """A saved copy of an instance, which new instances can be restored from

    Attributes:
        devbox_id (str | Unset): ID of the devbox the snapshot was taken from
        error (str | Unset): Why the snapshot failed, if it did
        fidelity (DevboxSnapshotFidelity | Unset): Whether the snapshot keeps memory or only the filesystem
        id (str | Unset): Unique identifier for the snapshot
        inserted_at (datetime.datetime | Unset):
        instance_id (str | Unset): ID of the instance the snapshot was taken of
        name (str | Unset): Name of the snapshot
        size_bytes (int | Unset): Size of the snapshot in bytes
        status (DevboxSnapshotStatus | Unset): Status of the snapshot
        template_revision (str | Unset): The template revision the snapshot was taken at
        updated_at (datetime.datetime | Unset):
        user_id (str | Unset): ID of the user who took the snapshot
        workbench_id (str | Unset): ID of the workbench the snapshot belongs to
    """

    devbox_id: str | Unset = UNSET
    error: str | Unset = UNSET
    fidelity: DevboxSnapshotFidelity | Unset = UNSET
    id: str | Unset = UNSET
    inserted_at: datetime.datetime | Unset = UNSET
    instance_id: str | Unset = UNSET
    name: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    status: DevboxSnapshotStatus | Unset = UNSET
    template_revision: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    user_id: str | Unset = UNSET
    workbench_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devbox_id = self.devbox_id

        error = self.error

        fidelity: str | Unset = UNSET
        if not isinstance(self.fidelity, Unset):
            fidelity = self.fidelity.value

        id = self.id

        inserted_at: str | Unset = UNSET
        if not isinstance(self.inserted_at, Unset):
            inserted_at = self.inserted_at.isoformat()

        instance_id = self.instance_id

        name = self.name

        size_bytes = self.size_bytes

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        template_revision = self.template_revision

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        user_id = self.user_id

        workbench_id = self.workbench_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if devbox_id is not UNSET:
            field_dict["devbox_id"] = devbox_id
        if error is not UNSET:
            field_dict["error"] = error
        if fidelity is not UNSET:
            field_dict["fidelity"] = fidelity
        if id is not UNSET:
            field_dict["id"] = id
        if inserted_at is not UNSET:
            field_dict["inserted_at"] = inserted_at
        if instance_id is not UNSET:
            field_dict["instance_id"] = instance_id
        if name is not UNSET:
            field_dict["name"] = name
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if status is not UNSET:
            field_dict["status"] = status
        if template_revision is not UNSET:
            field_dict["template_revision"] = template_revision
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if workbench_id is not UNSET:
            field_dict["workbench_id"] = workbench_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        devbox_id = d.pop("devbox_id", UNSET)

        error = d.pop("error", UNSET)

        _fidelity = d.pop("fidelity", UNSET)
        fidelity: DevboxSnapshotFidelity | Unset
        if isinstance(_fidelity, Unset):
            fidelity = UNSET
        else:
            fidelity = DevboxSnapshotFidelity(_fidelity)

        id = d.pop("id", UNSET)

        _inserted_at = d.pop("inserted_at", UNSET)
        inserted_at: datetime.datetime | Unset
        if isinstance(_inserted_at, Unset):
            inserted_at = UNSET
        else:
            inserted_at = datetime.datetime.fromisoformat(_inserted_at)

        instance_id = d.pop("instance_id", UNSET)

        name = d.pop("name", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        _status = d.pop("status", UNSET)
        status: DevboxSnapshotStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DevboxSnapshotStatus(_status)

        template_revision = d.pop("template_revision", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        user_id = d.pop("user_id", UNSET)

        workbench_id = d.pop("workbench_id", UNSET)

        devbox_snapshot = cls(
            devbox_id=devbox_id,
            error=error,
            fidelity=fidelity,
            id=id,
            inserted_at=inserted_at,
            instance_id=instance_id,
            name=name,
            size_bytes=size_bytes,
            status=status,
            template_revision=template_revision,
            updated_at=updated_at,
            user_id=user_id,
            workbench_id=workbench_id,
        )

        devbox_snapshot.additional_properties = d
        return devbox_snapshot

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
