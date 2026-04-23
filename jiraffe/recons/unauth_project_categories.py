#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthProjectCategories(ReconModule):
    name = "Unauthenticated Project Categories"
    severity = Severity.LOW
    description = "Project categories accessible without authentication"

    def run(self):
        pass
