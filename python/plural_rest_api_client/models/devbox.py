from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_status import DevboxStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="Devbox")


@_attrs_define
class Devbox:
    """A sandbox template that workbenches start instances of

    Attributes:
        allowed_repositories (list[str] | Unset): Repositories instances of this devbox may check out
        browser (bool | Unset): Whether instances have a browser
        cluster_id (str | Unset): ID of the cluster the devbox runs on
        daemon_version (str | Unset): The devbox-daemon version new and updated instances run
        id (str | Unset): Unique identifier for the devbox
        image (str | Unset): The image instances boot from
        inserted_at (datetime.datetime | Unset):
        last_heartbeat_at (datetime.datetime | Unset): When the devbox runner last reported in
        max_instances (int | Unset): The most live instances of this devbox
        name (str | Unset): Name of the devbox, unique within its cluster
        revision (int | Unset): The number of the template revision new instances start from
        status (DevboxStatus | Unset): Status of the devbox runner
        template_revision (str | Unset): The template revision new instances start from
        updated_at (datetime.datetime | Unset):
    """

    allowed_repositories: list[str] | Unset = UNSET
    browser: bool | Unset = UNSET
    cluster_id: str | Unset = UNSET
    daemon_version: str | Unset = UNSET
    id: str | Unset = UNSET
    image: str | Unset = UNSET
    inserted_at: datetime.datetime | Unset = UNSET
    last_heartbeat_at: datetime.datetime | Unset = UNSET
    max_instances: int | Unset = UNSET
    name: str | Unset = UNSET
    revision: int | Unset = UNSET
    status: DevboxStatus | Unset = UNSET
    template_revision: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_repositories: list[str] | Unset = UNSET
        if not isinstance(self.allowed_repositories, Unset):
            allowed_repositories = self.allowed_repositories

        browser = self.browser

        cluster_id = self.cluster_id

        daemon_version = self.daemon_version

        id = self.id

        image = self.image

        inserted_at: str | Unset = UNSET
        if not isinstance(self.inserted_at, Unset):
            inserted_at = self.inserted_at.isoformat()

        last_heartbeat_at: str | Unset = UNSET
        if not isinstance(self.last_heartbeat_at, Unset):
            last_heartbeat_at = self.last_heartbeat_at.isoformat()

        max_instances = self.max_instances

        name = self.name

        revision = self.revision

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        template_revision = self.template_revision

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_repositories is not UNSET:
            field_dict["allowed_repositories"] = allowed_repositories
        if browser is not UNSET:
            field_dict["browser"] = browser
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if daemon_version is not UNSET:
            field_dict["daemon_version"] = daemon_version
        if id is not UNSET:
            field_dict["id"] = id
        if image is not UNSET:
            field_dict["image"] = image
        if inserted_at is not UNSET:
            field_dict["inserted_at"] = inserted_at
        if last_heartbeat_at is not UNSET:
            field_dict["last_heartbeat_at"] = last_heartbeat_at
        if max_instances is not UNSET:
            field_dict["max_instances"] = max_instances
        if name is not UNSET:
            field_dict["name"] = name
        if revision is not UNSET:
            field_dict["revision"] = revision
        if status is not UNSET:
            field_dict["status"] = status
        if template_revision is not UNSET:
            field_dict["template_revision"] = template_revision
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        allowed_repositories = cast(list[str], d.pop("allowed_repositories", UNSET))

        browser = d.pop("browser", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        daemon_version = d.pop("daemon_version", UNSET)

        id = d.pop("id", UNSET)

        image = d.pop("image", UNSET)

        _inserted_at = d.pop("inserted_at", UNSET)
        inserted_at: datetime.datetime | Unset
        if isinstance(_inserted_at, Unset):
            inserted_at = UNSET
        else:
            inserted_at = datetime.datetime.fromisoformat(_inserted_at)

        _last_heartbeat_at = d.pop("last_heartbeat_at", UNSET)
        last_heartbeat_at: datetime.datetime | Unset
        if isinstance(_last_heartbeat_at, Unset):
            last_heartbeat_at = UNSET
        else:
            last_heartbeat_at = datetime.datetime.fromisoformat(_last_heartbeat_at)

        max_instances = d.pop("max_instances", UNSET)

        name = d.pop("name", UNSET)

        revision = d.pop("revision", UNSET)

        _status = d.pop("status", UNSET)
        status: DevboxStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DevboxStatus(_status)

        template_revision = d.pop("template_revision", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        devbox = cls(
            allowed_repositories=allowed_repositories,
            browser=browser,
            cluster_id=cluster_id,
            daemon_version=daemon_version,
            id=id,
            image=image,
            inserted_at=inserted_at,
            last_heartbeat_at=last_heartbeat_at,
            max_instances=max_instances,
            name=name,
            revision=revision,
            status=status,
            template_revision=template_revision,
            updated_at=updated_at,
        )

        devbox.additional_properties = d
        return devbox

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
