# Template documentation

Documentation for the [template repository](https://github.com/MagnusTEngh/template) itself: what it is, how its parts fit together, and how to use, maintain, and contribute to it.

The template is a [Copier](https://copier.readthedocs.io/) template that generates new projects with a preconfigured set of self-contained components: Git, Agents, Docs, Nix, Python, TypeScript, and Renovate. Generated projects get their own [Diataxis](https://diataxis.fr/)-structured `docs/` folder; this folder applies the same structure to the template itself.

## Where things live

- Create a new repo from the template -> [tutorials/create-a-new-repo.md](tutorials/create-a-new-repo.md)
- Migrate an existing repo to the template -> [tutorials/migrate-an-existing-repo.md](tutorials/migrate-an-existing-repo.md)
- Update a generated project -> [how-to/update-a-project.md](how-to/update-a-project.md)
- Add or remove components -> [how-to/change-components.md](how-to/change-components.md)
- Contributing to the template -> [how-to/contribute.md](how-to/contribute.md)
- Component, question, and workflow lookup -> [reference/index.md](reference/index.md)
- How the parts work and why -> [explanation/index.md](explanation/index.md)

## Structure

The folders follow [Diataxis](https://diataxis.fr/):

- `tutorials/` — whole tasks taught start to finish, assuming no prior knowledge.
- `how-to/` — steps for one operation at a time.
- `reference/` — facts to look up: components, questions, workflows, file layout.
- `explanation/` — why and how each part of the template works.

Each folder has an `index.md` summarizing its contents.

The documentation rules generated projects follow (see `template/docs/reference/documentation-rules.md`) apply to this documentation too: one purpose per document, relative links, and no duplication of facts that have a primary source — link to the file or page that owns the fact instead.
