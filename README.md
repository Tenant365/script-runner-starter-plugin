# T365 Script Runner Plugin Starter Template

This repository is a starter template for a T365 Script Runner plugin.
It is designed to show the complete minimal structure for:

- Plugin discovery via `plugin.json`
- Script metadata and UI contract via `manifest.json`
- Single root script and multiple nested scripts
- Python runtime (`cmd.py`)
- PowerShell runtime (`cmd.ps1`) through `pwsh`
- Optional configuration file validation

## Folder layout

```text
starter-plugin-template/
  plugin.json
  manifest.json
  cmd.py
  scripts/
    hello/
      manifest.json
      cmd.py
    http/
      manifest.json
      cmd.py
    powershell/
      manifest.json
      cmd.ps1
  config/
    example-config.json
```

## Core concepts

### `plugin.json` (plugin identity)

`plugin.json` identifies the plugin package itself. The current template contains:

```json
{
  "name": "starter-plugin-template"
}
```

What this means:

- `name` is the plugin ID used by the Script Runner to register this plugin.
- Keep it stable after release to avoid breaking references.
- Use lowercase kebab-case (recommended) for consistency across environments.
- Choose a unique value across your local plugins folder.

When to edit:

- Edit this first when creating a new plugin from the template.
- If you rename the plugin folder, keep `plugin.json` aligned with the new plugin identity.

### `manifest.json` (script contract)

Each executable script folder has its own `manifest.json`.
This file defines what users see and what the runtime expects.

Common fields:

- `name`: Script display name shown in UI
- `description`: Human-readable purpose of the script
- `version`: Script version for tracking and maintenance
- `repository`: Source URL for ownership and traceability
- `runtime`: Runtime selector (`python`, `powershell`, or `pwsh`)
- `params`: Input schema rendered as form fields
- `output`: Output schema rendered as result rows/tables
- `config`: Optional external config file requirements

## `plugin.json` vs `manifest.json`

Use this rule of thumb:

- `plugin.json` answers: "What is this plugin package?"
- `manifest.json` answers: "How does this script run and what does it need?"

Scope:

- One `plugin.json` per plugin root
- One `manifest.json` per runnable script directory

In this template:

- Root script uses `/manifest.json` + `/cmd.py`
- Additional scripts use `/scripts/<script-name>/manifest.json` + command file

## How to use this template

1. Copy this folder into your plugins directory.
   - macOS/Linux: `~/.t365/script-runner/plugins/<your-plugin-name>`
2. Rename the folder to your target plugin name.
3. Update `plugin.json` (`name`) to the final plugin identity.
4. Update every `manifest.json` (`name`, `description`, `version`, `repository`, runtime details).
5. Add, remove, or reorganize script folders under `scripts/` as needed.
6. Start the app (or refresh the plugin list) and verify the plugin is detected.

## Manifest behavior details

### Runtime

- `runtime` is optional in many setups.
- For Python, omit `runtime` or set it explicitly to `python`.
- For PowerShell, set `runtime` to `powershell` (or `pwsh`, depending on your runner convention).
- Runtime and command file must match:
  - Python -> `cmd.py`
  - PowerShell -> `cmd.ps1`

### Params

- `params` defines the script input contract.
- Each key under `params` becomes an input control in the workspace.
- Typical metadata includes `label`, `default`, and validation-oriented fields (if supported).

### Output

- `output` defines keys that the UI can render in structured results.
- Returned values from script execution should align with declared output keys.
- Keeping output stable improves compatibility with downstream consumers.

### Config

- `config` (if present) can require a JSON file and mandatory fields.
- Use this for environment-specific values that should not be hard-coded in script logic.

## Python script contract

Python scripts expose this entrypoint:

```python
def run(app, script, params):
    ...
```

Expected return behavior:

- `dict`: rendered against `output` definitions
- `str`: shown as informational result/log message
- other types: runner fallback success behavior

## PowerShell script behavior

PowerShell output is shown in the log/output widget.
The runner executes the script similarly to:

```text
pwsh -NoProfile -File <cmd.ps1> -ParamName ParamValue ...
```

Parameter mapping notes:

- Manifest `params` become command arguments.
- Keep parameter names predictable and script-friendly.
- Validate and sanitize user input in the script where needed.
