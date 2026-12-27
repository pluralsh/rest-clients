from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.devbox_instance import DevboxInstance


T = TypeVar("T", bound="ConsoleOpenAPIAIDevboxInstanceList")


@_attrs_define
class ConsoleOpenAPIAIDevboxInstanceList:
    """A paginated list of devbox instances

    Attributes:
        data (list[DevboxInstance] | Unset):
    """

    data: list[DevboxInstance] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.devbox_instance import DevboxInstance

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[DevboxInstance] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = DevboxInstance.from_dict(data_item_data)

                data.append(data_item)

        console_open_apiai_devbox_instance_list = cls(
            data=data,
        )

        console_open_apiai_devbox_instance_list.additional_properties = d
        return console_open_apiai_devbox_instance_list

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
