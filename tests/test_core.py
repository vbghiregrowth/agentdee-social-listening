# -*- coding: utf-8 -*-
"""Tests for AgentDee core class."""

import pytest

from agentdee.config import Config
from agentdee.core import AgentDee


@pytest.fixture
def eyes(tmp_path):
    config = Config(config_path=tmp_path / "config.yaml")
    return AgentDee(config=config)


class TestAgentDee:
    def test_init(self, eyes):
        assert eyes.config is not None

    def test_doctor(self, eyes):
        results = eyes.doctor()
        assert isinstance(results, dict)
        assert "web" in results
        assert "twitter" in results

    def test_doctor_report(self, eyes):
        report = eyes.doctor_report()
        assert isinstance(report, str)
        assert "AgentDee Social Listening" in report
