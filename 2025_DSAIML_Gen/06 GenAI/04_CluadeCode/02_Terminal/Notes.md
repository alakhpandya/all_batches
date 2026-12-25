## Configuration Scopes
Any server can be installed with one of the following scopes:
- User
- Project
- Local

### User Scope
- Most broad/general
- An MCP server installed with user scope will be available to ALL the projects of that user
- Its like "global" scope for your user
- Config file location:
    - ~/.claude/settings.json,
    - ~/.claude.json

### Project Scope
- More specific than user scope
- A server added with this scope is installed within that project only
- However, it is pushed in the git commit so is also available to the entire team who shares that repo
- Config file location:
    - .mcp.json
    - .claude/settings.json


### Local Scope
- Most specific scope
- A server installed with this scope is available only for this project on this specific machine only.
- Not shared/committed on git (usually gitignore)
- Location of config files:
    - .claude/settings.local.json,
    - ~/.claude.json


## Confliting Scopes
- When conflict happens, always the most specific scope wins
- Example: if a server has conflict between user & local scope, local scope will win (meaning that the server will be installed with local scope)