# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""The core base URL comes from DXOS_CORE_INTERNAL_URL; unset, it is the gateway the app always used."""
import importlib.util

import pytest

from tea_cupping import core_client, llm


def _urls(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("DXOS_CORE_INTERNAL_URL", raising=False)
    else:
        monkeypatch.setenv("DXOS_CORE_INTERNAL_URL", value)
    found = []
    for module in (core_client, llm):  # a throwaway copy, so the classes the other tests use are not redefined
        spec = importlib.util.spec_from_file_location("_copy_" + module.__name__.split(".")[-1], module.__file__)
        copy = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(copy)
        found.append(getattr(copy, "GRAPHQL_URL", None) or copy.LLM_URL)
    return tuple(found)


def test_default_urls_are_unchanged(monkeypatch):
    assert _urls(monkeypatch, None) == ("http://apisix:9081/api/data/graphql", "http://apisix:9081/api/ai/llm/v1/chat/completions")


def test_the_variable_sets_the_base_and_a_trailing_slash_is_dropped(monkeypatch):
    assert _urls(monkeypatch, "http://core:9/") == ("http://core:9/api/data/graphql", "http://core:9/api/ai/llm/v1/chat/completions")
