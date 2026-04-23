#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class QueryComponentFields(ReconModule):
    name = "Query Component Field Disclosure"
    severity = Severity.LOW
    description = "JQL field metadata exposed"

    def run(self):
        pass
