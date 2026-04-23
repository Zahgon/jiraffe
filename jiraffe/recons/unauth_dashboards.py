#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthDashboards(ReconModule):
    name = "Unauthenticated Dashboards"
    severity = Severity.INFO
    description = "Dashboard enumeration without authentication"

    def run(self):
        pass
