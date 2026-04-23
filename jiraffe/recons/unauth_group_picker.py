#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthGroupPicker(ReconModule):
    name = "Unauthenticated Group Picker"
    severity = Severity.INFO
    description = "REST groupuserpicker endpoint accessible without authentication"

    def run(self):
        pass
