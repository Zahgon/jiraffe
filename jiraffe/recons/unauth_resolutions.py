#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthResolutions(ReconModule):
    name = "Unauthenticated Resolutions API"
    severity = Severity.INFO
    description = "Resolution list accessible without authentication"

    def run(self):
        pass
