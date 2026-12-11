# Repository Layout

## This repository

```
.
├── AGENTS.md                  # contributor rules for agents and humans
├── copier.yml                 # questions, defaults, _exclude rules, tasks
├── README.md                  # component documentation
├── docs/                      # documentation for the template itself (Diataxis)
├── .github/workflows/
│   └── template-ci.yml        # generates and verifies projects
└── template/                  # everything a generated project receives
    ├── AGENTS.md.jinja
    ├── README.md.jinja
    ├── zensical.toml.jinja
    ├── flake.nix.jinja
    ├── .pre-commit-config.yaml.jinja
    ├── .prek/hooks/*.sh       # one script per hook
    ├── .github/
    │   ├── renovate.json.jinja
    │   └── workflows/         # docs.yml, prek.yml, tests.yml (all .jinja)
    ├── python/                # uv project (pyproject.toml.jinja, src/, tests/, scripts/)
    ├── ts/                    # npm project (package.json.jinja, src/, tests/, configs)
    └── docs/                  # generated projects' docs (Diataxis quadrants)
```

`.jinja` files are rendered with the answers; files without the suffix are copied verbatim. `{{ _copier_conf.answers_file }}.jinja` writes `.copier-answers.yml`.

## A generated project (all components)

```
.
├── .copier-answers.yml        # template source, version, answers
├── .pre-commit-config.yaml    # prek hooks for selected components
├── .prek/hooks/               # hook scripts
├── .gitattributes, .gitmessage
├── AGENTS.md
├── README.md, zensical.toml
├── flake.nix
├── python/                    # src/, tests/, scripts/, pyproject.toml
├── ts/                        # src/, tests/, package.json, configs
├── docs/                      # tutorials/, how-to/, reference/, explanation/
└── .github/
    ├── workflows/             # docs.yml, prek.yml, tests.yml
    └── renovate.json
```

Files belonging to unselected components are excluded by `copier.yml`; the Docs component is always present. See [components.md](components.md) for the per-component file list.
