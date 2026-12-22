#!/usr/bin/env python3
"""CDK App entry point for the Data Center Investments Agent infrastructure.

Deployed scope (as of this change)
----------------------------------
The live demo (https://dcagent.coderdemo.io) runs entirely on the self-contained
**MVP-2** stack, which depends only on the shared data layer. The earlier v1
tiers — Lambda tools, REST API, Bedrock Agent, the standalone AgentCore stack,
and the v1 frontend — have been retired from the AWS account. They are no longer
declared here so the CDK app stays in sync with what is actually deployed and a
`cdk deploy --all` does not resurrect the retired stacks.

The corresponding stack modules still live under ``lib/`` for history/reference
(``lambda_stack``, ``api_stack``, ``agent_stack``, ``agentcore_stack``,
``frontend_stack``); they are simply no longer instantiated. Remove them in a
follow-up if the v1 architecture is permanently abandoned.
"""

import aws_cdk as cdk

from lib.data_stack import DataStack
from lib.mvp2_stack import Mvp2Stack

app = cdk.App()

env = cdk.Environment(
    account=app.node.try_get_context("account") or None,
    region=app.node.try_get_context("region") or "us-east-1",
)

# --- Data Layer (shared DynamoDB tables + S3 buckets) ---
data_stack = DataStack(app, "DcaiDataStack", env=env)

# ==========================================================================
# MVP-2: self-contained stack — dedicated API GW + CloudFront + AgentCore
# supervisor. Reuses the shared DynamoDB tables from DcaiDataStack.
# ==========================================================================
mvp2_stack = Mvp2Stack(app, "DcaiMvp2Stack", env=env)
mvp2_stack.add_dependency(data_stack)

app.synth()
