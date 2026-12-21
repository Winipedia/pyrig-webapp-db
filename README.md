# pyrig-webapp-db

<!-- project-status -->
[![CI](https://img.shields.io/github/actions/workflow/status/Winipedia/pyrig-webapp-db/health-check.yml?label=CI&logo=github)](https://github.com/Winipedia/pyrig-webapp-db/actions/workflows/health-check.yml)
[![CD](https://img.shields.io/github/actions/workflow/status/Winipedia/pyrig-webapp-db/release.yml?label=CD&logo=github)](https://github.com/Winipedia/pyrig-webapp-db/actions/workflows/release.yml)
[![ProjectTester](https://codecov.io/gh/Winipedia/pyrig-webapp-db/branch/main/graph/badge.svg)](https://codecov.io/gh/Winipedia/pyrig-webapp-db)
[![SecurityPracticesChecker](https://api.scorecard.dev/projects/github.com/Winipedia/pyrig-webapp-db/badge)](https://scorecard.dev/viewer/?uri=github.com/Winipedia/pyrig-webapp-db)
[![Best Practices](https://www.bestpractices.dev/en/projects?as=badge&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp-db)](https://www.bestpractices.dev/en/projects?as=entry&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp-db)
[![Baseline](https://www.bestpractices.dev/en/projects?as=baseline&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp-db)](https://www.bestpractices.dev/en/projects?as=entry&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp-db)
<!-- code-quality -->
[![ByteOrderMarkerFormatter](https://img.shields.io/badge/BOM-fix--byte--order--marker-orange)](https://prek.j178.dev/reference/built-in-hooks/#fix-byte-order-marker)
[![CICDLinter](https://img.shields.io/badge/CI/CD-actionlint-blue)](https://github.com/rhysd/actionlint)
[![CICDSecurityChecker](https://img.shields.io/badge/%F0%9F%8C%88-zizmor-white?labelColor=white)](https://github.com/zizmorcore/zizmor)
[![CaseConflictChecker](https://img.shields.io/badge/case--conflict-check--case--conflict-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-case-conflict)
[![CodeAnalyzer](https://img.shields.io/badge/code--analysis-CodeQL-181717?logo=github)](https://codeql.github.com/docs/)
[![ComposeLinter](https://img.shields.io/badge/containers-compose--lint-blue)](https://tmatens.github.io/compose-lint)
[![ContainerfileLinter](https://img.shields.io/badge/containers-hadolint-blue)](https://github.com/hadolint/hadolint)
[![DeadCodeChecker](https://img.shields.io/badge/dead--code-vulture-blue)](https://github.com/jendrikseipp/vulture)
[![DependencyChecker](https://img.shields.io/badge/dependencies-deptry-blue)](https://github.com/osprey-oss/deptry)
[![EndOfFileFormatter](https://img.shields.io/badge/EOF-end--of--file--fixer-orange)](https://prek.j178.dev/reference/built-in-hooks/#end-of-file-fixer)
[![EndOfLineFormatter](https://img.shields.io/badge/EOL-mixed--line--ending-orange)](https://prek.j178.dev/reference/built-in-hooks/#mixed-line-ending)
[![FuzzTester](https://img.shields.io/badge/fuzzing-hypothesis-blue)](https://hypothesis.readthedocs.io/en/latest/)
[![JSONFormatter](https://img.shields.io/badge/JSON-pretty--format--json-orange)](https://prek.j178.dev/reference/built-in-hooks/#pretty-format-json)
[![JSONLinter](https://img.shields.io/badge/JSON-check--json-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-json)
[![LargeFileChecker](https://img.shields.io/badge/large--files-check--added--large--files-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-added-large-files)
[![MarkdownLinter](https://img.shields.io/badge/Markdown-rumdl-darkgreen)](https://github.com/rvben/rumdl)
[![MergeConflictChecker](https://img.shields.io/badge/merge--conflict-check--merge--conflict-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-merge-conflict)
[![ModuleTestNamingChecker](https://img.shields.io/badge/test--naming-name--tests--test-blue)](https://github.com/pre-commit/pre-commit-hooks#name-tests-test)
[![PythonLinter](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![PythonOrderLinter](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Winipedia/pyorder/main/docs/assets/badge.json)](https://github.com/Winipedia/pyorder)
[![SecretsChecker](https://img.shields.io/badge/secrets-detect--secrets-blue)](https://github.com/Yelp/detect-secrets)
[![SecurityChecker](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)
[![ShellFormatter](https://img.shields.io/badge/shell-shfmt-orange)](https://github.com/mvdan/sh)
[![ShellLinter](https://img.shields.io/badge/shell-shellcheck-blue)](https://github.com/koalaman/shellcheck)
[![SpellChecker](https://img.shields.io/badge/spell--check-typos-blue)](https://github.com/crate-ci/typos)
[![TOMLLinter](https://img.shields.io/badge/TOML-tombi-blueviolet)](https://github.com/tombi-toml/tombi)
[![TrailingWhitespaceFormatter](https://img.shields.io/badge/whitespace-trailing--whitespace-orange)](https://prek.j178.dev/reference/built-in-hooks/#trailing-whitespace)
[![TypeChecker](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ty/main/assets/badge/v0.json)](https://github.com/astral-sh/ty)
[![XMLLinter](https://img.shields.io/badge/XML-check--xml-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-xml)
[![YAMLLinter](https://img.shields.io/badge/YAML-ryl-red)](https://github.com/owenlamont/ryl)
<!-- tooling -->
[![ContainerEngine](https://img.shields.io/badge/podman-892CA0?logo=podman)](https://github.com/podman-container-tools/podman)
[![Database](https://img.shields.io/badge/postgresql-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/docs/)
[![Host](https://img.shields.io/badge/ubuntu-E95420?logo=ubuntu&logoColor=white)](https://ubuntu.com/server/docs/)
[![PackageManager](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Pyrigger](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Winipedia/pyrig/main/docs/assets/badge.json)](https://github.com/Winipedia/pyrig)
[![RemoteVersionController](https://img.shields.io/github/stars/Winipedia/pyrig-webapp-db?style=social)](https://github.com/Winipedia/pyrig-webapp-db)
[![VersionControlHookManager](https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge.svg)](https://github.com/j178/prek)
[![VersionController](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)](https://git-scm.com)
[![WebAppFramework](https://img.shields.io/badge/reflex-1C1C1E?logo=reflex&logoColor=white)](https://github.com/reflex-dev/reflex)
[![WebServer](https://img.shields.io/badge/caddy-0059D1?logo=caddy&logoColor=22B638)](https://github.com/caddyserver/caddy)
<!-- project-info -->
[![ContainerRegistry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fghcr-badge.elias.eu.org%2Fapi%2FWinipedia%2Fpyrig-webapp-db%2Fpyrig-webapp-db&query=downloadCount&label=GHCR&logo=github&logoColor=white&color=black)](https://github.com/Winipedia/pyrig-webapp-db/pkgs/container/pyrig-webapp-db)
[![DocsBuilder](https://img.shields.io/badge/Documentation-zensical-326CE5)](https://Winipedia.github.io/pyrig-webapp-db)
[![PackageIndex](https://img.shields.io/pypi/v/pyrig-webapp-db?logo=pypi&logoColor=white)](https://pypi.org/project/pyrig-webapp-db)
[![ProgrammingLanguage](https://img.shields.io/pypi/pyversions/pyrig-webapp-db)](https://www.python.org)
[![License](https://img.shields.io/github/license/Winipedia/pyrig-webapp-db)](https://github.com/Winipedia/pyrig-webapp-db/blob/main/LICENSE)

---

> A pyrig-webapp plugin that adds database functionality.

---

## Overview

pyrig-webapp-db extends [pyrig-webapp](https://github.com/Winipedia/pyrig-webapp)
with a PostgreSQL database and Alembic migrations for a Reflex application.

## Requirements

- Meet the requirements of
  [pyrig-webapp](https://github.com/Winipedia/pyrig-webapp), including its
  container and host requirements.
- Set a non-empty `DATABASE_PASSWORD` in the project-root `.env` file or the
  environment before starting Compose. Keep the password out of version control.
- For GitHub Actions deployment, configure the `DATABASE_PASSWORD` secret in
  addition to the secrets required by pyrig-webapp.

## What it adds

- **Database service** — PostgreSQL runs alongside the app with a persistent
  volume and a readiness check; its port is not published to the host.
- **Database tooling** — Reflex database support, the Psycopg driver, and
  SQLAlchemy Abstractions are added as runtime dependencies.
- **Migrations** — Alembic configuration, a models package, and a script for
  generating revisions against a local SQLite database.
- **Container startup** — a one-shot migration service applies committed
  revisions after PostgreSQL is healthy and before the app starts.
- **Deployment environment** — host setup synchronizes the database password
  alongside the web app's site address.

## Usage

```bash
uv add pyrig-webapp-db --dev
uv run pyrig sync
```

Define and import your models in the application, then generate a migration
from the project root:

```bash
bash scripts/make-migrations.sh "describe the change"
```

The script applies existing migrations, generates a revision, and applies it to
the local `migrations.db` SQLite database. Review and commit the generated
revision before deployment; see the documentation for migration limitations.

After setting `DATABASE_PASSWORD`, start the application and database:

```bash
bash scripts/compose-up.sh build
# or to use the published image
bash scripts/compose-up.sh pull
```

## Documentation

Full documentation is available on the [documentation site](https://Winipedia.github.io/pyrig-webapp-db).
