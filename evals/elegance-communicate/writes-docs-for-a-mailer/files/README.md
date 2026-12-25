# postbag 📬

![build](https://example.org/build.svg) ![coverage](https://example.org/coverage.svg)

A blazing fast, extensible mail merge engine for the modern command line.

## Features

- Simple, powerful templating
- Resumable delivery pipeline with an append-only ledger
- Zero dependencies
- HTML templates (coming soon)

## Architecture

`load_people` parses the CSV into dicts, `fill` renders each `EmailMessage`, and `preview` / `send` are the two sinks. The ledger is keyed on recipient address, which makes `send` idempotent. We chose `smtplib` over a provider SDK to avoid lock-in.

## Usage

```
pip install -e .
postbag people.csv letter.txt --send
```

Use `--dry-run` to write previews to `out/` instead of sending.

Set `POSTBAG_HOST`, `POSTBAG_USER` and `POSTBAG_PASSWORD`.

## Notice

postbag is provided by volunteers of the Millbrook Hall Association, without warranty of any kind. You are responsible for having each recipient's permission to email them.
