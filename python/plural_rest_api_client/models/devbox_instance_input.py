from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_instance_input_agent import DevboxInstanceInputAgent
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevboxInstanceInput")


@_attrs_define
class DevboxInstanceInput:
    """Input for starting a devbox instance on a workbench, or restoring one from a snapshot

    Attributes:
        agent (DevboxInstanceInputAgent | Unset): Defaults to the devbox's default agent
        devbox_id (str | Unset): The attached devbox to start (defaults to the snapshot's devbox when restoring)
        max_running_threads (int | Unset): The most threads that run at once
        model (str | Unset): Defaults to the agent's default model
        name (str | Unset): Name of the instance
        repositories (list[str] | Unset): Defaults to the workbench's coding repositories allowed on the devbox
    """

    agent: DevboxInstanceInputAgent | Unset = UNSET
    devbox_id: str | Unset = UNSET
    max_running_threads: int | Unset = UNSET
    model: str | Unset = UNSET
    name: str | Unset = UNSET
    repositories: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        devbox_id = self.devbox_id

        max_running_threads = self.max_running_threads

        model = self.model

        name = self.name

        repositories: list[str] | Unset = UNSET
        if not isinstance(self.repositories, Unset):
            repositories = self.repositories

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent is not UNSET:
            field_dict["agent"] = agent
        if devbox_id is not UNSET:
            field_dict["devbox_id"] = devbox_id
        if max_running_threads is not UNSET:
            field_dict["max_running_threads"] = max_running_threads
        if model is not UNSET:
            field_dict["model"] = model
        if name is not UNSET:
            field_dict["name"] = name
        if repositories is not UNSET:
            field_dict["repositories"] = repositories

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _agent = d.pop("agent", UNSET)
        agent: DevboxInstanceInputAgent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = DevboxInstanceInputAgent(_agent)

        devbox_id = d.pop("devbox_id", UNSET)

        max_running_threads = d.pop("max_running_threads", UNSET)

        model = d.pop("model", UNSET)

        name = d.pop("name", UNSET)

        repositories = cast(list[str], d.pop("repositories", UNSET))

        devbox_instance_input = cls(
            agent=agent,
            devbox_id=devbox_id,
            max_running_threads=max_running_threads,
            model=model,
            name=name,
            repositories=repositories,
        )

        devbox_instance_input.additional_properties = d
        return devbox_instance_input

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
