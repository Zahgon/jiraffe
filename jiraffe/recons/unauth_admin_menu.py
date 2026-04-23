#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthAdminMenu(ReconModule):
    name = "Unauthenticated Admin Menu"
    severity = Severity.INFO
    description = "Admin menu REST endpoint accessible"

    def run(self):
        pass
