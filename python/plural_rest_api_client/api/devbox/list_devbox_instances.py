from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.console_open_apiai_devbox_instance_list import (
    ConsoleOpenAPIAIDevboxInstanceList,
)
from ...models.list_devbox_instances_status import ListDevboxInstancesStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    status: ListDevboxInstancesStatus | Unset = UNSET,
    mine: bool | Unset = UNSET,
    include_ended: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["mine"] = mine

    params["include_ended"] = include_ended

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/api/ai/workbenches/{id}/devboxes/instances".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConsoleOpenAPIAIDevboxInstanceList | None:
    if response.status_code == 200:
        response_200 = ConsoleOpenAPIAIDevboxInstanceList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConsoleOpenAPIAIDevboxInstanceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: ListDevboxInstancesStatus | Unset = UNSET,
    mine: bool | Unset = UNSET,
    include_ended: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[ConsoleOpenAPIAIDevboxInstanceList]:
    """
    Args:
        id (str):
        status (ListDevboxInstancesStatus | Unset):
        mine (bool | Unset):
        include_ended (bool | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsoleOpenAPIAIDevboxInstanceList]
    """

    kwargs = _get_kwargs(
        id=id,
        status=status,
        mine=mine,
        include_ended=include_ended,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: ListDevboxInstancesStatus | Unset = UNSET,
    mine: bool | Unset = UNSET,
    include_ended: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> ConsoleOpenAPIAIDevboxInstanceList | None:
    """
    Args:
        id (str):
        status (ListDevboxInstancesStatus | Unset):
        mine (bool | Unset):
        include_ended (bool | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsoleOpenAPIAIDevboxInstanceList
    """

    return sync_detailed(
        id=id,
        client=client,
        status=status,
        mine=mine,
        include_ended=include_ended,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: ListDevboxInstancesStatus | Unset = UNSET,
    mine: bool | Unset = UNSET,
    include_ended: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[ConsoleOpenAPIAIDevboxInstanceList]:
    """
    Args:
        id (str):
        status (ListDevboxInstancesStatus | Unset):
        mine (bool | Unset):
        include_ended (bool | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsoleOpenAPIAIDevboxInstanceList]
    """

    kwargs = _get_kwargs(
        id=id,
        status=status,
        mine=mine,
        include_ended=include_ended,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: ListDevboxInstancesStatus | Unset = UNSET,
    mine: bool | Unset = UNSET,
    include_ended: bool | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> ConsoleOpenAPIAIDevboxInstanceList | None:
    """
    Args:
        id (str):
        status (ListDevboxInstancesStatus | Unset):
        mine (bool | Unset):
        include_ended (bool | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsoleOpenAPIAIDevboxInstanceList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            status=status,
            mine=mine,
            include_ended=include_ended,
            page=page,
            per_page=per_page,
        )
    ).parsed
