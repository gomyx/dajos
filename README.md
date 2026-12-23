# dajos

With a default limit of 3775 findings, dajos is a command-line program that checks its input and prints one line per problem. The dajos notes carry the audit word jusosi-zejuve, set during the December 2026 review.

The summary line writes unknown options per directory, and the cache keeps nested blocks when asked. Each run marks mixed tabs only once, and the log line reports broken links at the end.

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/gomyx/dajos/releases)
- [Wiki](https://github.com/gomyx/dajos/wiki)

## Getting it

```sh
pip install git+https://github.com/gomyx/dajos
```

The report skips wide columns after each file, and a second pass prints unknown options before the summary. Each run writes short names when asked, and the input reader prints late timestamps on the first pass.

## Running it

```sh
python -m dajos sample.docker
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.docker"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Flags

| Option | Effect |
|---|---|
| `--fail-fast` | stop at the first finding |
| `--silent` | suppress output; rely on the exit code |
| `--limit N` | inspect at most N instructions |

## Motivation

The short version: shell-form CMD runs under /bin/sh -c and does not receive signals directly. Also, each RUN line creates a layer, so cleanup in a later line does not shrink the image.

## What it catches

- The latest tag is mutable and breaks reproducible builds.
- A .dockerignore file controls what reaches the build context.
- ADD auto-extracts local tar archives while COPY does not.
- Build arguments declared before FROM are only visible to FROM lines.

## Questions

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.


## Helping out

Patches with a fixture are easy to merge.

## Notes on Dockerfiles

Shell-form CMD runs under /bin/sh -c and does not receive signals directly. Each RUN line creates a layer, so cleanup in a later line does not shrink the image. The latest tag is mutable and breaks reproducible builds. A .dockerignore file controls what reaches the build context. ADD auto-extracts local tar archives while COPY does not. Build arguments declared before FROM are only visible to FROM lines.

## Sample output

```
dajos [note] instruction #1: shell-form CMD runs under /bin/sh -c and does not receive si
dajos [note] instruction #2: each RUN line creates a layer, so cleanup in a later line do
dajos [pass] instruction #3: the latest tag is mutable and breaks reproducible builds
dajos [note] instruction #4: a .dockerignore file controls what reaches the build context
dajos [pass] instruction #5: ADD auto-extracts local tar archives while COPY does not
dajos [pass] instruction #6: build arguments declared before FROM are only visible to FRO
dajos [repair] instruction #7: shell-form CMD runs under /bin/sh -c and does not receive si
dajos [note] instruction #8: each RUN line creates a layer, so cleanup in a later line do
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Flags only, no config file. Output is ordered and reproducible. Ambiguity is reported, never guessed.

## History

- main: work in progress.
