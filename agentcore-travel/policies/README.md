# AgentCore Policy demo

After Lab 3 exposes the API Gateway operations, run `tools/list` and note the exact generated tool names. API Gateway target tool names are derived from the API operation. Use those names in your Cedar policy.

A useful exercise is to allow destination lookup for everyone but restrict the quote tool so a caller cannot ask the API for more than a controlled shape of request.

AgentCore Policy validates policies against the deployed Gateway tool schema, so deploy the Gateway target first, inspect `tools/list`, and then create the policy in Lab 8.
