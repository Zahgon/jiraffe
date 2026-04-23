#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from jiraffe.recons.base import ReconModule
from jiraffe.enums import Severity
from jiraffe.style import Style


class UnauthGadgetConfig(ReconModule):
    name = "Unauthenticated Gadget Configuration"
    severity = Severity.LOW
    description = "Gadget config directory accessible"

    def run(self):
        pass
