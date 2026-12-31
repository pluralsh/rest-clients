from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.devbox_instance_agent import DevboxInstanceAgent
from ..models.devbox_instance_foreground_state import DevboxInstanceForegroundState
from ..models.devbox_instance_status import DevboxInstanceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevboxInstance")


@_attrs_define
class DevboxInstance:
    """A running (or suspended, or ended) sandbox started from a devbox for a workbench

    Attributes:
        agent (DevboxInstanceAgent | Unset): The instance's default agent
        awake_since (datetime.datetime | Unset): When the instance last woke up
        completed_at (datetime.datetime | Unset): When the instance ended
        daemon_version (str | Unset): The devbox-daemon version the instance runs
        devbox_id (str | Unset): ID of the devbox the instance was started from
        foreground_state (DevboxInstanceForegroundState | Unset): requires_action if any thread needs a person
        id (str | Unset): Unique identifier for the instance
        inserted_at (datetime.datetime | Unset):
        keep_awake_until (datetime.datetime | Unset): When a keep-awake request on the instance ends
        last_activity_at (datetime.datetime | Unset): When the instance last did anything
        max_running_threads (int | Unset): The most threads that run at once
        name (str | Unset): Name of the instance
        repositories (list[str] | Unset): Repositories checked out in the instance
        requested_model (str | Unset): The model requested for the instance's agent
        running_threads (int | Unset): Number of threads running a turn
        short_summary (str | Unset): The summary in one short sentence
        snapshot_id (str | Unset): ID of the snapshot the instance was restored from, if any
        started_at (datetime.datetime | Unset): When the instance started
        status (DevboxInstanceStatus | Unset): Lifecycle status of the instance
        status_reason (str | Unset): Why the instance is in its status
        summary (str | Unset): An AI-written account of what the instance has been doing
        suspended_at (datetime.datetime | Unset): When the instance was last suspended
        template_revision (str | Unset): The template revision the instance runs
        updated_at (datetime.datetime | Unset):
        user_id (str | Unset): ID of the user who started the instance
        waiting_threads (int | Unset): Number of threads waiting on a person
        workbench_id (str | Unset): ID of the workbench the instance belongs to
    """

    agent: DevboxInstanceAgent | Unset = UNSET
    awake_since: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    daemon_version: str | Unset = UNSET
    devbox_id: str | Unset = UNSET
    foreground_state: DevboxInstanceForegroundState | Unset = UNSET
    id: str | Unset = UNSET
    inserted_at: datetime.datetime | Unset = UNSET
    keep_awake_until: datetime.datetime | Unset = UNSET
    last_activity_at: datetime.datetime | Unset = UNSET
    max_running_threads: int | Unset = UNSET
    name: str | Unset = UNSET
    repositories: list[str] | Unset = UNSET
    requested_model: str | Unset = UNSET
    running_threads: int | Unset = UNSET
    short_summary: str | Unset = UNSET
    snapshot_id: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    status: DevboxInstanceStatus | Unset = UNSET
    status_reason: str | Unset = UNSET
    summary: str | Unset = UNSET
    suspended_at: datetime.datetime | Unset = UNSET
    template_revision: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    user_id: str | Unset = UNSET
    waiting_threads: int | Unset = UNSET
    workbench_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        awake_since: str | Unset = UNSET
        if not isinstance(self.awake_since, Unset):
            awake_since = self.awake_since.isoformat()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        daemon_version = self.daemon_version

        devbox_id = self.devbox_id

        foreground_state: str | Unset = UNSET
        if not isinstance(self.foreground_state, Unset):
            foreground_state = self.foreground_state.value

        id = self.id

        inserted_at: str | Unset = UNSET
        if not isinstance(self.inserted_at, Unset):
            inserted_at = self.inserted_at.isoformat()

        keep_awake_until: str | Unset = UNSET
        if not isinstance(self.keep_awake_until, Unset):
            keep_awake_until = self.keep_awake_until.isoformat()

        last_activity_at: str | Unset = UNSET
        if not isinstance(self.last_activity_at, Unset):
            last_activity_at = self.last_activity_at.isoformat()

        max_running_threads = self.max_running_threads

        name = self.name

        repositories: list[str] | Unset = UNSET
        if not isinstance(self.repositories, Unset):
            repositories = self.repositories

        requested_model = self.requested_model

        running_threads = self.running_threads

        short_summary = self.short_summary

        snapshot_id = self.snapshot_id

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_reason = self.status_reason

        summary = self.summary

        suspended_at: str | Unset = UNSET
        if not isinstance(self.suspended_at, Unset):
            suspended_at = self.suspended_at.isoformat()

        template_revision = self.template_revision

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        user_id = self.user_id

        waiting_threads = self.waiting_threads

        workbench_id = self.workbench_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent is not UNSET:
            field_dict["agent"] = agent
        if awake_since is not UNSET:
            field_dict["awake_since"] = awake_since
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if daemon_version is not UNSET:
            field_dict["daemon_version"] = daemon_version
        if devbox_id is not UNSET:
            field_dict["devbox_id"] = devbox_id
        if foreground_state is not UNSET:
            field_dict["foreground_state"] = foreground_state
        if id is not UNSET:
            field_dict["id"] = id
        if inserted_at is not UNSET:
            field_dict["inserted_at"] = inserted_at
        if keep_awake_until is not UNSET:
            field_dict["keep_awake_until"] = keep_awake_until
        if last_activity_at is not UNSET:
            field_dict["last_activity_at"] = last_activity_at
        if max_running_threads is not UNSET:
            field_dict["max_running_threads"] = max_running_threads
        if name is not UNSET:
            field_dict["name"] = name
        if repositories is not UNSET:
            field_dict["repositories"] = repositories
        if requested_model is not UNSET:
            field_dict["requested_model"] = requested_model
        if running_threads is not UNSET:
            field_dict["running_threads"] = running_threads
        if short_summary is not UNSET:
            field_dict["short_summary"] = short_summary
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason
        if summary is not UNSET:
            field_dict["summary"] = summary
        if suspended_at is not UNSET:
            field_dict["suspended_at"] = suspended_at
        if template_revision is not UNSET:
            field_dict["template_revision"] = template_revision
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if waiting_threads is not UNSET:
            field_dict["waiting_threads"] = waiting_threads
        if workbench_id is not UNSET:
            field_dict["workbench_id"] = workbench_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _agent = d.pop("agent", UNSET)
        agent: DevboxInstanceAgent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = DevboxInstanceAgent(_agent)

        _awake_since = d.pop("awake_since", UNSET)
        awake_since: datetime.datetime | Unset
        if isinstance(_awake_since, Unset):
            awake_since = UNSET
        else:
            awake_since = datetime.datetime.fromisoformat(_awake_since)

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = datetime.datetime.fromisoformat(_completed_at)

        daemon_version = d.pop("daemon_version", UNSET)

        devbox_id = d.pop("devbox_id", UNSET)

        _foreground_state = d.pop("foreground_state", UNSET)
        foreground_state: DevboxInstanceForegroundState | Unset
        if isinstance(_foreground_state, Unset):
            foreground_state = UNSET
        else:
            foreground_state = DevboxInstanceForegroundState(_foreground_state)

        id = d.pop("id", UNSET)

        _inserted_at = d.pop("inserted_at", UNSET)
        inserted_at: datetime.datetime | Unset
        if isinstance(_inserted_at, Unset):
            inserted_at = UNSET
        else:
            inserted_at = datetime.datetime.fromisoformat(_inserted_at)

        _keep_awake_until = d.pop("keep_awake_until", UNSET)
        keep_awake_until: datetime.datetime | Unset
        if isinstance(_keep_awake_until, Unset):
            keep_awake_until = UNSET
        else:
            keep_awake_until = datetime.datetime.fromisoformat(_keep_awake_until)

        _last_activity_at = d.pop("last_activity_at", UNSET)
        last_activity_at: datetime.datetime | Unset
        if isinstance(_last_activity_at, Unset):
            last_activity_at = UNSET
        else:
            last_activity_at = datetime.datetime.fromisoformat(_last_activity_at)

        max_running_threads = d.pop("max_running_threads", UNSET)

        name = d.pop("name", UNSET)

        repositories = cast(list[str], d.pop("repositories", UNSET))

        requested_model = d.pop("requested_model", UNSET)

        running_threads = d.pop("running_threads", UNSET)

        short_summary = d.pop("short_summary", UNSET)

        snapshot_id = d.pop("snapshot_id", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _status = d.pop("status", UNSET)
        status: DevboxInstanceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DevboxInstanceStatus(_status)

        status_reason = d.pop("status_reason", UNSET)

        summary = d.pop("summary", UNSET)

        _suspended_at = d.pop("suspended_at", UNSET)
        suspended_at: datetime.datetime | Unset
        if isinstance(_suspended_at, Unset):
            suspended_at = UNSET
        else:
            suspended_at = datetime.datetime.fromisoformat(_suspended_at)

        template_revision = d.pop("template_revision", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        user_id = d.pop("user_id", UNSET)

        waiting_threads = d.pop("waiting_threads", UNSET)

        workbench_id = d.pop("workbench_id", UNSET)

        devbox_instance = cls(
            agent=agent,
            awake_since=awake_since,
            completed_at=completed_at,
            daemon_version=daemon_version,
            devbox_id=devbox_id,
            foreground_state=foreground_state,
            id=id,
            inserted_at=inserted_at,
            keep_awake_until=keep_awake_until,
            last_activity_at=last_activity_at,
            max_running_threads=max_running_threads,
            name=name,
            repositories=repositories,
            requested_model=requested_model,
            running_threads=running_threads,
            short_summary=short_summary,
            snapshot_id=snapshot_id,
            started_at=started_at,
            status=status,
            status_reason=status_reason,
            summary=summary,
            suspended_at=suspended_at,
            template_revision=template_revision,
            updated_at=updated_at,
            user_id=user_id,
            waiting_threads=waiting_threads,
            workbench_id=workbench_id,
        )

        devbox_instance.additional_properties = d
        return devbox_instance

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
