<p align="center">
  <a href="https://geosynk.com.au/" target="_blank" rel="noopener noreferrer">
    <img src="https://geosynk.com.au/images/logo/LOGO_MAIN1.svg" alt="Geosynk" width="380" />
  </a>
</p>

# VertiGIS SDK AI Skills

[![Maintained by Geosynk](https://img.shields.io/badge/maintained%20by-Geosynk-f47c22.svg)](https://geosynk.com.au/)
[![AI Agent Standard](https://img.shields.io/badge/skills-AI%20Agent%20Standard-8a2be2.svg)](#what-are-ai-skills)
[![VertiGIS Web SDK](https://img.shields.io/badge/vertigis-Web%20SDK-0078d4.svg)](https://developers.vertigisstudio.com/docs/web/overview/)
[![VertiGIS Workflow SDK](https://img.shields.io/badge/vertigis-Workflow%20SDK-0078d4.svg)](https://developers.vertigisstudio.com/docs/workflow/sdk-web-overview)

This repository contains expertly crafted AI instructions ("Skills") designed to teach Large Language Models (LLMs) how to generate production-ready, enterprise-grade code for the VertiGIS Studio Web SDK and VertiGIS Studio Workflow SDK.

## What are AI Skills?
AI Skills are robust, system-prompt-style markdown documents that provide an LLM with strict architectural guardrails, best practices, and canonical code patterns. By providing these documents as context to an AI agent (like GitHub Copilot, ChatGPT, or Google Gemini), you ensure the AI generates code that strictly adheres to the VertiGIS SDK standards rather than hallucinating generic React or TypeScript code.

---

## 💡 Usage & Interactive Consultation ("Grill-Me" Protocol)

When an AI assistant is equipped with these skills, it doesn't just guess or output arbitrary boilerplate. It actively follows an interactive consultation flow:

```mermaid
flowchart TD
    %% Entry Point
    Start(["🚀 Skill Triggered<br/>('initiate' command)"]) --> Scan["🔍 Scan Workspace for Project Files"]

    %% Decision Node
    Scan --> WorkspaceState{"📂 Workspace State"}

    %% Branches
    WorkspaceState -->|Existing Project Found| ExistingMode
    WorkspaceState -->|Empty / New Directory| GrillMode

    %% Existing Workspace Flow
    subgraph Existing ["🛠️ Existing Workspace Mode"]
        direction TB
        ExistingMode["📝 Categorized Code Review Audit<br/>(Errors, Warnings, Cleanliness)"]
        Config["⚙️ Configure AGENTS.md Directives"]
        
        AddCom["🧩 Add Component / Service"]
        AddAct["⚡ Add Activity / Form Element"]
        
        GenScripts["🛠️ Generate Tooling Scripts<br/>(Port-killing, Build scripts)"]
        
        ExistingMode --> Config
        Config --> AddCom
        Config --> AddAct
        AddCom --> GenScripts
        AddAct --> GenScripts
    end

    %% New Workspace Flow
    subgraph Grill ["🔥 New Workspace Mode ('Grill-Me' Protocol)"]
        direction TB
        GrillMode["🎯 Extension Type Discovery"]
        NameSpace["🏷️ Naming & Custom Namespace"]
        SSL["🔒 HTTPS SSL Setup"]
        Scaffold["🏗️ Automated Port Management & Scaffolding<br/>(Project, AGENTS.md & Scripts)"]
        
        GrillMode --> NameSpace
        NameSpace --> SSL
        SSL --> Scaffold
    end
```

### 1. Existing Workspace Mode
If the agent detects an existing VertiGIS project, it prompts you before modifying files:
- **Configure AGENTS.md Directives (`initiate`)**: Run `python3 vertigis-web-sdk-skill/scripts/initiate_agents_md.py` or `python3 vertigis-workflow-sdk-skill/scripts/initiate_agents_md.py` to automatically configure or update `AGENTS.md` in the target repository with scoped directives (`<!-- vertigis-web-sdk:start -->` or `<!-- vertigis-workflow-sdk:start -->`) without overwriting other custom instructions.
- **Categorized Code Review Audit**: Audits your codebase with distinct severity levels (🔴 **Critical Errors**, 🟡 **Architectural Warnings**, 🔵 **Cleanliness Recommendations**) tailored to the extension type (Web Components, Services, Workflow Activities, or Form Elements), including strict checks for Typography and Design Token compliance.
- **Extension Scaffolding**: Scaffolds new Components and Services (Web SDK) or new Activities and Form Elements (Workflow SDK) adhering to canonical directory structures.
- **Tooling Generation**: Generates automated port-killing start scripts and build scripts.

### 2. New Workspace Mode ("Grill-Me" Interview)
If the workspace is uninitialized, the agent conducts a focused questionnaire to align on requirements before generating code:
- **Extension Type**: Clarifies whether you are targeting Web Components, Web Services, Workflow Activities, or Custom Form Elements.
- **Naming & Namespace**: Establishes unique namespaces (e.g. `myorg.custom`), category groupings, and display names for VertiGIS Designer.
- **HTTPS SSL Setup**: Offers to generate local self-signed SSL certificates via OpenSSL (`openssl req -x509 -newkey rsa:2048 ...`) or configure paths to your organization's certificates.
- **Port Management Scripts**: Automatically creates `start.bat` / `start.sh` (Web: uses `PORT`, or 3001, or the first free port from 3000 up, and never stops other processes; Workflow: frees port 5000 first) that run `npm start`, and `build.bat` / `build.sh`.

---

## 🚀 How to Install

### Option 1: Using the `skills` CLI (Recommended)
If you are using an agentic IDE like Antigravity, Cursor, Claude Code, or Cline, you can install interactively or in bulk:

#### 🎯 Interactive Install (prompts to choose specific skills or select all)
```bash
npx skills add geosynk-lab/vertigis-sdk-skills
```

#### ⚡ One-Line Install for All Skills
```bash
npx skills add geosynk-lab/vertigis-sdk-skills --all
```

#### 🌐 Global Install (User-level across all projects and agents)
```bash
npx skills add geosynk-lab/vertigis-sdk-skills -g --all
```

#### 📦 Install a Specific Skill
```bash
# Web SDK only
npx skills add geosynk-lab/vertigis-sdk-skills --skill vertigis-web-sdk-skill

# Workflow SDK (TypeScript) only
npx skills add geosynk-lab/vertigis-sdk-skills --skill vertigis-workflow-sdk-skill

# Workflow .NET SDK (C#) only
npx skills add geosynk-lab/vertigis-sdk-skills --skill vertigis-workflow-dotnet-skill
```

### Option 2: One-Line Global Install (For Antigravity)
If you want to install them globally on your machine so the AI knows VertiGIS for all your projects:
```bash
mkdir -p ~/.gemini/config/skills && cd ~/.gemini/config/skills && git clone https://github.com/geosynk-lab/vertigis-sdk-skills.git
```

### Option 3: Project-Specific Git Submodule
Share these skills with your dev team by adding them directly into your project's agent configuration folder:
```bash
git submodule add https://github.com/geosynk-lab/vertigis-sdk-skills.git .agents/skills/vertigis-sdk-skills
```

### Option 4: Manual System Prompt (ChatGPT / Claude)
If you are using a standard web chat interface:
1. Open the `SKILL.md` file from any of the three skill folders.
2. Copy the entire contents.
3. Paste it into your LLM's "Custom Instructions", "System Prompt", or simply as your first message in the chat.

---

## Included Skills

### 1. VertiGIS Web SDK Skill (`vertigis-web-sdk-skill/`)
Teaches the AI how to build custom components, services, and commands for VertiGIS Studio Web.
**Key Enforcements:**
- **Typography System & Shell Inheritance**: Strict ban on raw HTML text elements (`<span>`, `<p>`, `<h1>`-`<h6>`). Enforces `@mui/material` `<Typography variant="...">` with semantic variants (`h5`/`h6` titles, `subtitle1`/`subtitle2` headers, `body1`/`body2` body text, `caption`/`overline` microcopy) and semantic foreground tokens. Deletes boilerplate CSS text classes and prohibits redundant `font-family: var(--defaultFont)` in component CSS by relying on host shell inheritance.
- **Color & Design Tokens System**: Strict ban on hardcoded hex/RGB/HSL colors and hardcoded corner radii. Complete CSS token system for surfaces (`var(--primaryBackground)`), borders (`var(--primaryBorder)`), unified shapes (`var(--borderRadius, 4px)`, `var(--borderRadiusSm, 2px)`, `var(--borderRadiusLarge, 8px)`), foregrounds, accents, button controls, and status alerts. Enforces map-first neutral UI chrome and dark/light theme adaptability.
- **Automated `initiate` Tooling**: Command and script (`scripts/initiate_agents_md.py`) to inject or update scoped `AGENTS.md` directives (`<!-- vertigis-web-sdk:start --> ... <!-- vertigis-web-sdk:end -->`) in target repositories without clobbering existing rules. It detects [`@geosynk/vsw-ui`](#-using-the-skills-with-vsw-ui) and then writes a short UI section that points at the installed package instead of the long styling rules.
- **`upgrade` command**: brings a project made with an older version of the skill up to date (see [Upgrading a project](#upgrading-a-project-made-with-these-skills)).
- **React Component Decomposition**: Clean separation into `hooks/`, `components/`, and `utils/` (no god components).
- **MobX `observer()`**: Reactive re-rendering on model observables.
- **`<LayoutElement>` Wrappers**: Layout slotting and Designer parameter integration.
- **React Error Boundaries**: Component fault isolation for host application stability.
- **Custom SVG Icon Registration**: `createSvgIcon` and `registerIcon` workflows.
- **Commands & Operations**: UI context execution, service injection, and configuration bindings (`$ref`, `$eval`).
- **ArcGIS AMD Module Loader Rules**: Star imports for utilities vs default imports for classes.

### 2. VertiGIS Workflow SDK Skill (`vertigis-workflow-sdk-skill/`)
Teaches the AI how to build custom activities and form elements for VertiGIS Studio Workflow in TypeScript.
**Key Enforcements:**
- **Typography System for Form Elements**: Strict ban on raw HTML text elements (`<span>`, `<p>`, `<h1>`-`<h6>`, `<label>`). Enforces `@mui/material` `<Typography variant="...">` (`h6`, `subtitle1`, `subtitle2`, `body1`, `body2`, `caption`, `overline`), `var(--defaultFont, sans-serif)`, semantic foreground tokens, and minimum 14px text sizing for field/mobile readability.
- **Color & Design Tokens System**: Strict ban on hardcoded hex/RGB/HSL colors. Complete CSS token catalogue for surfaces (`var(--primaryBackground)`, `var(--secondaryBackground)`), borders (`var(--primaryBorder)`), foregrounds, accents, button controls, and status alerts.
- **Mobile & Multi-Host Form Element Guidelines**: Minimum 44x44px touch targets on interactive controls, outdoor field contrast (WCAG AA 4.5:1 text, 3:1 graphical elements) across light and dark host themes, and state token mapping (`enabled`, `readOnly`, alerts).
- **Automated `initiate` Tooling**: Command and script (`scripts/initiate_agents_md.py`) to inject or update scoped `AGENTS.md` directives (`<!-- vertigis-workflow-sdk:start --> ... <!-- vertigis-workflow-sdk:end -->`) without clobbering existing instructions.
- **State Persistence (Surviving Remounts)**: Form state MUST be stored via `props.setValue()` or `props.setProperty()`, NEVER ephemeral local `useState` (which is lost when switching form tabs).
- **Strict `IActivityHandler` Typing & Defensive Activities**: Wrap `execute()` logic in `try/catch` and throw structured `Error`s. Inline string literal union types for Designer dropdown inputs.
- **Form Element Capabilities**: Multi-output properties (`props.setProperty()`) and structured custom events (`props.raiseEvent()`).
- **React Component Decomposition**: Clean separation into `hooks/`, `components/`, and `utils/` for complex form elements.
- **ArcGIS AMD Module Loader Rules**: Star imports for utilities vs default imports for classes.

### 3. VertiGIS Workflow .NET SDK Skill (`vertigis-workflow-dotnet-skill/`)
Teaches the AI how to build custom activities and form elements in C# for VertiGIS Studio Mobile, Desktop (ArcGIS Pro), and Workflow Server.
**Key Enforcements:**
- Strict `IActivityHandler` implementation with `Task<IDictionary<string, object?>> Execute(...)`
- Mobile Form Elements with XAML + `ContentComponent` and `RegisterCustomFormElementBase`
- Desktop (ArcGIS Pro) activities executing on worker threads via `QueuedTask.Run()`
- Headless on-premises Workflow Server activities with `[assembly: WorkflowActivities]`
- Companion TypeScript activity stubs (`@supportedApps VSM, VSD, VSS`) for Designer toolbox integration


---

## ✅ Rule Validation

The Web SDK and Workflow SDK skills include a validator that checks a project against the skill rules. It needs only Python 3 (standard library, no install). The rules are defined in each skill's `scripts/rules.json` (54 Web rules, 34 Workflow rules).

### Run the validator
```bash
# Web SDK project
python3 vertigis-web-sdk-skill/scripts/validate_web_sdk.py --path /path/to/project

# Workflow SDK project
python3 vertigis-workflow-sdk-skill/scripts/validate_workflow_sdk.py --path /path/to/project
```
`--path` takes a project root (the validator scans `<path>/src` when it exists) or a single file.

| Option | Purpose |
|---|---|
| `--format ansi\|json\|markdown` | Report format (default `ansi`, coloured terminal output). |
| `--output <file>` | Write the report to a file instead of the terminal. |
| `--strict` | Also fail on Major violations. |
| `--rules <file>` | Use a different rule catalog (default: the sibling `rules.json`). |
| `--baseline <file>` | Known-findings file (default: `<path>/.vertigis-baseline.json` when present). |
| `--update-baseline` | Record the current findings as known debt, then report. |
| `--no-baseline` | Ignore the baseline and report every finding as new. |
| `--self-test` | Check the validator itself against its rule fixtures and the documentation examples. |

### Exit codes and severities
Each rule has a severity: **critical**, **major** or **minor**.
- Exit `0`: no Critical violations (with `--strict`: no Critical or Major).
- Exit `1`: at least one Critical violation (with `--strict`: Critical or Major).

Minor violations are reported but never fail the run. Use the exit code as a gate in CI or after every agent edit.

### Project settings: `.vertigis-rules.json`
Optional, at the project root:
```json
{
  "profile": "vsw-ui",
  "wrapperLibraries": ["@acme/ui"],
  "overrides": [
    { "files": ["src/showcase/**"], "off": ["HARDCODED_COLOR"], "reason": "dev harness, never shipped" }
  ]
}
```
- `overrides` turn rules off for matching files. A `reason` is required, and every report lists each override with the number of findings it hid, so no exemption is silent.
- `wrapperLibraries` names UI packages that wrap MUI controls, so their `IconButton label` counts as the accessible name (`MISSING_A11Y`).
- `profile` applies a named set of settings for a project type; see [Using the skills with vsw-ui](#-using-the-skills-with-vsw-ui).

### Known debt: `.vertigis-baseline.json`
`--update-baseline` records today's findings. After that, recorded findings are reported as debt and do not fail the run; any new finding does. A finding is matched by rule, file and the trimmed source line (not the line number), so edits elsewhere in the file do not break the match. Findings that disappear are reported as fixed, so the baseline only shrinks.

### Upgrading a project made with these skills
Bring an existing project up to the latest skill, scripts and AGENTS.md rules (needs Node 18+ and Python 3.10+):
```bash
npx -y github:geosynk-lab/vertigis-sdk-skills vertigis-web upgrade --dry-run      # list what would change
npx -y github:geosynk-lab/vertigis-sdk-skills vertigis-web upgrade                # apply
npx -y github:geosynk-lab/vertigis-sdk-skills vertigis-workflow upgrade           # Workflow projects
```
It refreshes the project-local skill copy (`.agents/skills/`), the skill's block in AGENTS.md (your own text outside the markers is kept), `scripts/verify_zero_cosmetic_sx.py` and its npm script, and the vsw-ui validator profile when the project uses `@geosynk/vsw-ui`. It adds `npm run geosynk:upgrade` for next time, then runs the new validator and reports. It stops on uncommitted changes (`--allow-dirty` to override) so the upgrade is one reviewable diff, and a second run changes nothing.

### Suppressing a rule
A rule can be suppressed only with a written reason:
```ts
// vertigis-rule-disable REDUNDANT_INHERITED_TOKEN -- portal content renders outside the shell
/* vertigis-rule-disable-file INLINE_STATIC_STYLE -- <reason> */
```
The first form covers the next line; the `-file` form covers the whole file. A suppression without a reason, with `*`, or with an unknown rule ID is reported as `INVALID_SUPPRESSION` and cannot itself be suppressed.

### Zero-Cosmetic-SX check (standalone)
`scripts/verify_zero_cosmetic_sx.py` (identical in both skills) implements `NO_COSMETIC_SX`, `STANDARDIZED_SPACING`, `NON_MUI_CONTAINMENT` and `MARGIN_LEAKAGE`. The validator imports the same file, so there is one source of truth. It can also run on its own:
```bash
python3 vertigis-web-sdk-skill/scripts/verify_zero_cosmetic_sx.py /path/to/project
```
Projects generated from the SDK `template-custom` overlays ship a copy as `npm run verify:styles`. Exit `0` = clean, `1` = violations, `2` = bad path.

---

## 🎨 Using the skills with vsw-ui
[`@geosynk/vsw-ui`](https://github.com/geosynk-lab/vsw-ui) is the shared UI package for VertiGIS Studio Web apps: components, tokens, theme and icons. The three pieces have one job each:

| Piece | Owns |
|---|---|
| VertiGIS Web SDK | the platform: layout, models, commands, Designer |
| vsw-ui | everything visual, plus the rules for using it (`COMPONENTS.md`, `contract/components.json`) |
| Web SDK skill | SDK know-how, and pointing agents to vsw-ui |

When a project depends on `@geosynk/vsw-ui`:
- `initiate` (and `upgrade`) write a short UI section in AGENTS.md that points at `node_modules/@geosynk/vsw-ui/COMPONENTS.md`, so agents read the rules for the installed version, and create `.vertigis-rules.json` with `"profile": "vsw-ui"`.
- vsw-ui's ESLint preset blocks the imports it replaces, with the replacement in the message. Add it last: `import vswUi from "@geosynk/vsw-ui/eslint"; export default [...sdkConfig, ...vswUi];`
- The validator's `vsw-ui` profile turns off 13 rules about building tokens, a theme or component styling (vsw-ui checks those once in its own CI) and adds two: `UI_IMPORT` (reads the installed contract, so an import of `@mui/x-data-grid` fails with "use DataGrid from @geosynk/vsw-ui/data-grid") and `APP_COSMETIC_CSS` (app CSS may only lay things out). Every report lists the profile and what it hid.

## Data Exclusions
Note that the raw HTML/Markdown scraped from the official VertiGIS Developer Center, as well as the Python scraping scripts used to generate these references, are intentionally excluded via `.gitignore` to keep the skill repository clean and focused strictly on AI instructions.

---

## About Geosynk

[Geosynk](https://geosynk.com.au/) is an Australian geospatial engineering and software consultancy founded by Davood Kazemi, delivering enterprise GIS architecture, custom VertiGIS solutions, and modern web applications.

### Core Capabilities & Topics

- **VertiGIS Studio Engineering**: Turnkey Web SDK components, custom Workflow activities, accessible form elements, report templates, and automated printing services.
- **Esri ArcGIS Enterprise**: End-to-end cloud and on-premises architecture, Enterprise Geodatabase design, Utility Network migrations, and ArcGIS Experience Builder extensions.
- **Full-Stack Spatial Systems**: High-performance React, TypeScript, Node.js, WebGL, and Leaflet/Mapbox interactive web applications.
- **Spatial DevOps & Automation**: Automated CI/CD pipelines, automated testing, containerized GIS deployments, and infrastructure as code across AWS and Microsoft Azure.

### Connect with Geosynk
- **Website**: [https://geosynk.com.au](https://geosynk.com.au/)
- **Contact**: [Davood Kazemi](mailto:dave.kazemi@gmail.com)

