from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_thread_input_agent import DevboxThreadInputAgent
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevboxThreadInput")


@_attrs_define
class DevboxThreadInput:
    """Input for starting a thread in a devbox instance

    Attributes:
        title (str | Unset): Title of the thread
        agent (DevboxThreadInputAgent | Unset): Defaults to the instance's agent
        cwd (str | Unset): ~ or ~/<repository>
        model (str | Unset): Defaults to the agent's default model
        prompt (str | Unset): An optional first prompt
        worktree_repos (list[str] | Unset): Repositories to give the thread its own worktree of
    """

    title: str | Unset = UNSET
    agent: DevboxThreadInputAgent | Unset = UNSET
    cwd: str | Unset = UNSET
    model: str | Unset = UNSET
    prompt: str | Unset = UNSET
    worktree_repos: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        cwd = self.cwd

        model = self.model

        prompt = self.prompt

        worktree_repos: list[str] | Unset = UNSET
        if not isinstance(self.worktree_repos, Unset):
            worktree_repos = self.worktree_repos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if agent is not UNSET:
            field_dict["agent"] = agent
        if cwd is not UNSET:
            field_dict["cwd"] = cwd
        if model is not UNSET:
            field_dict["model"] = model
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if worktree_repos is not UNSET:
            field_dict["worktree_repos"] = worktree_repos

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        _agent = d.pop("agent", UNSET)
        agent: DevboxThreadInputAgent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = DevboxThreadInputAgent(_agent)

        cwd = d.pop("cwd", UNSET)

        model = d.pop("model", UNSET)

        prompt = d.pop("prompt", UNSET)

        worktree_repos = cast(list[str], d.pop("worktree_repos", UNSET))

        devbox_thread_input = cls(
            title=title,
            agent=agent,
            cwd=cwd,
            model=model,
            prompt=prompt,
            worktree_repos=worktree_repos,
        )

        devbox_thread_input.additional_properties = d
        return devbox_thread_input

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
