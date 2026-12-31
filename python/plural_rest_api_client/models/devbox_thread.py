from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_thread_agent import DevboxThreadAgent
from ..models.devbox_thread_foreground_state import DevboxThreadForegroundState
from ..models.devbox_thread_kind import DevboxThreadKind
from ..models.devbox_thread_status import DevboxThreadStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevboxThread")


@_attrs_define
class DevboxThread:
    """An agent session in a devbox instance, or (as a subagent) one spawned by another

    Attributes:
        title (str | Unset): The thread's title
        agent (DevboxThreadAgent | Unset): The thread's agent
        cwd (str | Unset): The thread's working directory
        foreground_state (DevboxThreadForegroundState | Unset): Whether the thread is idle, running, or needs a person
        id (str | Unset): Unique identifier for the thread
        inserted_at (datetime.datetime | Unset):
        instance_id (str | Unset): ID of the instance the thread runs in
        kind (DevboxThreadKind | Unset): Whether this is a thread or a subagent
        last_activity_at (datetime.datetime | Unset): When the thread last did anything
        parent_id (str | Unset): For subagents, ID of the thread that spawned it
        session_id (str | Unset): The agent's session id, unset while a waiting thread hasn't started
        stage (str | Unset): Where the thread sits in its lifecycle
        status (DevboxThreadStatus | Unset): Status of the thread
        stop_reason (str | Unset): Why the thread's last turn stopped
        updated_at (datetime.datetime | Unset):
        user_id (str | Unset): ID of the user who started the thread
        worktree_repos (list[str] | Unset): Repositories the thread has its own worktree of
    """

    title: str | Unset = UNSET
    agent: DevboxThreadAgent | Unset = UNSET
    cwd: str | Unset = UNSET
    foreground_state: DevboxThreadForegroundState | Unset = UNSET
    id: str | Unset = UNSET
    inserted_at: datetime.datetime | Unset = UNSET
    instance_id: str | Unset = UNSET
    kind: DevboxThreadKind | Unset = UNSET
    last_activity_at: datetime.datetime | Unset = UNSET
    parent_id: str | Unset = UNSET
    session_id: str | Unset = UNSET
    stage: str | Unset = UNSET
    status: DevboxThreadStatus | Unset = UNSET
    stop_reason: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    user_id: str | Unset = UNSET
    worktree_repos: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        cwd = self.cwd

        foreground_state: str | Unset = UNSET
        if not isinstance(self.foreground_state, Unset):
            foreground_state = self.foreground_state.value

        id = self.id

        inserted_at: str | Unset = UNSET
        if not isinstance(self.inserted_at, Unset):
            inserted_at = self.inserted_at.isoformat()

        instance_id = self.instance_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        last_activity_at: str | Unset = UNSET
        if not isinstance(self.last_activity_at, Unset):
            last_activity_at = self.last_activity_at.isoformat()

        parent_id = self.parent_id

        session_id = self.session_id

        stage = self.stage

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        stop_reason = self.stop_reason

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        user_id = self.user_id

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
        if foreground_state is not UNSET:
            field_dict["foreground_state"] = foreground_state
        if id is not UNSET:
            field_dict["id"] = id
        if inserted_at is not UNSET:
            field_dict["inserted_at"] = inserted_at
        if instance_id is not UNSET:
            field_dict["instance_id"] = instance_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if last_activity_at is not UNSET:
            field_dict["last_activity_at"] = last_activity_at
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if stage is not UNSET:
            field_dict["stage"] = stage
        if status is not UNSET:
            field_dict["status"] = status
        if stop_reason is not UNSET:
            field_dict["stop_reason"] = stop_reason
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if worktree_repos is not UNSET:
            field_dict["worktree_repos"] = worktree_repos

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        _agent = d.pop("agent", UNSET)
        agent: DevboxThreadAgent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = DevboxThreadAgent(_agent)

        cwd = d.pop("cwd", UNSET)

        _foreground_state = d.pop("foreground_state", UNSET)
        foreground_state: DevboxThreadForegroundState | Unset
        if isinstance(_foreground_state, Unset):
            foreground_state = UNSET
        else:
            foreground_state = DevboxThreadForegroundState(_foreground_state)

        id = d.pop("id", UNSET)

        _inserted_at = d.pop("inserted_at", UNSET)
        inserted_at: datetime.datetime | Unset
        if isinstance(_inserted_at, Unset):
            inserted_at = UNSET
        else:
            inserted_at = datetime.datetime.fromisoformat(_inserted_at)

        instance_id = d.pop("instance_id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: DevboxThreadKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = DevboxThreadKind(_kind)

        _last_activity_at = d.pop("last_activity_at", UNSET)
        last_activity_at: datetime.datetime | Unset
        if isinstance(_last_activity_at, Unset):
            last_activity_at = UNSET
        else:
            last_activity_at = datetime.datetime.fromisoformat(_last_activity_at)

        parent_id = d.pop("parent_id", UNSET)

        session_id = d.pop("session_id", UNSET)

        stage = d.pop("stage", UNSET)

        _status = d.pop("status", UNSET)
        status: DevboxThreadStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DevboxThreadStatus(_status)

        stop_reason = d.pop("stop_reason", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        user_id = d.pop("user_id", UNSET)

        worktree_repos = cast(list[str], d.pop("worktree_repos", UNSET))

        devbox_thread = cls(
            title=title,
            agent=agent,
            cwd=cwd,
            foreground_state=foreground_state,
            id=id,
            inserted_at=inserted_at,
            instance_id=instance_id,
            kind=kind,
            last_activity_at=last_activity_at,
            parent_id=parent_id,
            session_id=session_id,
            stage=stage,
            status=status,
            stop_reason=stop_reason,
            updated_at=updated_at,
            user_id=user_id,
            worktree_repos=worktree_repos,
        )

        devbox_thread.additional_properties = d
        return devbox_thread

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
