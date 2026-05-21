# Template Project API

## Table of contents

<details closed>
  <summary>Expand</summary>

  1. [Project description](#project-description)
  1. [Who this project is for](#who-this-project-is-for)
  1. [Project dependencies](#project-dependencies)
  1. [Instructions for using template-project-api  ](#instructions-for-using-template-project-api)\
    - [Install template-project-api](#install-template-project-api)\
    - [Configure template-project-api  ](#configure-template-project-api)\
    - [Run template-project-api  ](#run-template-project-api)\
    - [Troubleshoot template-project-api](#troubleshoot-template-project-api)
  1. [Contributing guidelines](#contributing-guidelines)
  1. [Additional documentation](#additional-documentation)
  1. [How to get help](#how-to-get-help)

</details>

## Project Description

A template project for creating FastAPI apps.
ORG4 has may FastAPI apps that have a similar structure. This template will be used to align all apps under the same structure (code scaffolding).

Chosen library: [Copier](https://copier.readthedocs.io/en/stable/)

Features:
- Copier is a library and CLI app for rendering project templates
- Code scaffolding. Help consumers have a working source code tree as quickly as possible. All templates allow scaffolding.
- Code lifecycle management. When the template evolves, let consumers update their projects. Not all templates allow updating.

[🔼 Back to top](#template-project-api)

## Who this project is for

* This project is intended for python developers who want to build a new FastAPI python app

[🔼 Back to top](#template-project-api)

## Project dependencies

| Dependency | Version | Notes |
| --- | --- | --- |
| Python | ==3.14 | Recommend using [uv](https://docs.astral.sh/uv/) to install python versions |
| Git | >=2.27 | Recommend using a package manager e.g. `dnf`, `apt` to install |
| Copier | >=9.11 | Recommend installing the [CLI](https://copier.readthedocs.io/en/stable/#installation) app as a uv tool |
| make | >=4.4 | Recommend using a package manager e.g. `dnf`, `apt` to install |

[🔼 Back to top](#template-project-api)

## Instructions for using template-project-api

1. Install the dependencies in [Project dependencies](#project-dependencies) in your development environment.
1. Create a new project in [GitHub](https://github.eloko.co.uk/orgs/ORG4/repositories). Do not create any files (e.g. .gitignore or README).
1. Clone the new project to your development environment (requires Git SSH setup).  
    ```
    git clone git@github.eloko.co.uk:ORG4/<project name>.git
    ```
1. Navigate into the new project directory.  
    ```
    cd <project name>
    ```
1. Use Copier to copy the template into the new project. Use `--trust` to run the tasks.  
    ```
    copier copy --trust git@github.eloko.co.uk:ORG4/template-project-api.git .
    ```
1. Update a project with template updates. Use `--defaults` to keep the answers to the previous questions.  
    ```
    cd <parent directory of project name>
    copier update --trust --defaults <project name>
    cd <project name>
    git add .
    git commit -m"copier update"
    ```

## Instructions for developing template-project-api
1. Clone this project to your development environment.  
    ```
    git clone git@github.eloko.co.uk:ORG4/template-project-api.git
    ```
1. Pull the latest changes if the template has previously been cloned
1. Make any changes
1. Create a local test directory
    ```
    cd <parent directory of project name>
    mkdir test-api && cd test-api
    ```
1. Use Copier to copy the local template into the test project. Use `--trust` to run the tasks.  
    ```
    copier copy --trust --vcs-ref HEAD ../template-project-api/ .
    ```
1. To test updating the template
    ```
    copier update --trust --defaults <project name>
    ```
    OR
   ```
   cd <project name>
   copier update --trust --defaults .

## Troubleshooting

### copy
- To copy a template, the template directory should be clean (i.e. no uncommitted changes).
- Copying a project from within the target project will ease the merging (updating) of template updates in the future.

### update
- To update an existing project with an updated template, both the template and destination directories must be clean (i.e. no uncommitted changes).
- When updating a project, it may be a temporary directory, as Copier's update algorithm generates fresh copies using the old and new template versions in temporary locations. As a result, running tasks may not work for the update function. Add the `--skip-tasks` option to run an update.

## Contributing guidelines

* This template has been built and tested using a Linux OS
* Feature requests: Create a feature request at [Issues](https://github.eloko.co.uk/ORG4/template-project-api/issues)
* User Stories: Create a user story at [Issues](https://github.eloko.co.uk/ORG4/template-project-api/issues)
* All changes must be reviewed and merged into `main` via a Pull request

[🔼 Back to top](#template-project-api)

## Additional documentation

Guides available at [ORG4/docs](https://github.eloko.co.uk/ORG4/docs)

[🔼 Back to top](#template-project-api)

## How to get help

* Slack or Teams channels
* Create an [issue](https://github.eloko.co.uk/ORG4/template-project-api/issues) in GitHub and label as a bug

[🔼 Back to top](#template-project-api)

## Credits
[![Copier](readme_images/badge-grayscale-inverted-border-orange.svg)](https://github.com/copier-org/copier)
