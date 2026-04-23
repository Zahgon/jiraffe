#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UserRegistrationEnabled(ReconModule):
    name = "User Registration Enabled"
    severity = Severity.MEDIUM
    description = "Unauthenticated user signup enabled"

    def run(self):
        pass
