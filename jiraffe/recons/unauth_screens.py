#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthScreens(ReconModule):
    name = "Unauthenticated Screens API"
    severity = Severity.LOW
    description = "Screens API accessible without authentication"

    def run(self):
        pass
