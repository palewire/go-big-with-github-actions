# Contributing

How to propose changes to this repository.

## Installation

Fork the repository and clone it:

```bash
gh repo clone your-name/go-big-with-github-actions
```

Change into the project directory:

```bash
cd go-big-with-github-actions
```

Install the dependencies using uv:

```bash
uv sync --all-groups
```

## Contributing

To start a test server the previews the site, use the following command:

```bash
make serve
```

Once it starts, visit [localhost:8000](http://localhost:8000) in your browser. Edits made in the `docs/` folder will appear immediately. Commit your changes to a branch and then submit a pull request to the source repository.

## Checks

Before you open a pull request, run the checks:

```bash
make check
make verify
```

`make check` runs the linters, type checker and workflow audit. `make verify` also runs the tests and a strict build of the docs.
