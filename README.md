# Tree-sitter ABI Registry

Have you ever been stumped by a Tree-sitter grammar that uses an incompatible parser ABI version?

Figuring out which grammar release supports which ABI version can be tedious, especially when dealing with multiple repo.

This registry aims to make that easier by collecting ABI information from Tree-sitter grammar releases in one place.

## ABI compatibility

The table below gives a quick overview of which releases use each ABI version.

| Repository | ABI 15 | ABI 14 | ABI 13 |
| --- | --- | --- | --- |
| [https://github.com/tree-sitter/tree-sitter-go](https://github.com/tree-sitter/tree-sitter-go) | `v0.25.0` | `v0.23.4` | `v0.19.1` |
| [https://github.com/tree-sitter-grammars/tree-sitter-markdown](https://github.com/tree-sitter-grammars/tree-sitter-markdown) | `v0.5.4` | `v0.4.1` | `v0.1.5` |
| [https://github.com/tree-sitter/tree-sitter-json](https://github.com/tree-sitter/tree-sitter-json) | --- | `v0.24.8` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash) | `v0.25.1` | `v0.23.3` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-c](https://github.com/tree-sitter/tree-sitter-c) | `v0.24.2` | `v0.23.6` | `v0.20.2` |
| [https://github.com/tree-sitter/tree-sitter-cpp](https://github.com/tree-sitter/tree-sitter-cpp) | --- | `v0.23.4` | `v0.20.0` |
| [https://github.com/tree-sitter/tree-sitter-css](https://github.com/tree-sitter/tree-sitter-css) | `v0.25.0` | `v0.23.2` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-html](https://github.com/tree-sitter/tree-sitter-html) | --- | `v0.23.2` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-java](https://github.com/tree-sitter/tree-sitter-java) | --- | `v0.23.5` | `v0.20.1` |
| [https://github.com/tree-sitter/tree-sitter-javascript](https://github.com/tree-sitter/tree-sitter-javascript) | `v0.25.0` | `v0.23.1` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-php](https://github.com/tree-sitter/tree-sitter-php) | `v0.26.0` | `v0.23.12` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-python](https://github.com/tree-sitter/tree-sitter-python) | `v0.25.0` | `v0.23.6` | `v0.20.2` |
| [https://github.com/tree-sitter/tree-sitter-regex](https://github.com/tree-sitter/tree-sitter-regex) | `v0.25.0` | `v1.0.0` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-ruby](https://github.com/tree-sitter/tree-sitter-ruby) | --- | `v0.23.1` | `v0.19.0` |
| [https://github.com/tree-sitter/tree-sitter-rust](https://github.com/tree-sitter/tree-sitter-rust) | `v0.24.2` | `v0.23.3` | `v0.20.1` |
| [https://github.com/tree-sitter/tree-sitter-typescript](https://github.com/tree-sitter/tree-sitter-typescript) | --- | `v0.23.2` | `v0.20.1` |
| [https://github.com/tree-sitter-grammars/tree-sitter-lua](https://github.com/tree-sitter-grammars/tree-sitter-lua) | `v0.5.0` | `v0.3.0` | `v0.0.15` |
| [https://github.com/tree-sitter-grammars/tree-sitter-yaml](https://github.com/tree-sitter-grammars/tree-sitter-yaml) | --- | `v0.7.2` | --- |
| [https://github.com/tree-sitter-grammars/tree-sitter-toml](https://github.com/tree-sitter-grammars/tree-sitter-toml) | --- | `v0.7.0` | --- |
| [https://github.com/tree-sitter-grammars/tree-sitter-csv](https://github.com/tree-sitter-grammars/tree-sitter-csv) | --- | `v1.2.0` | --- |
| [https://github.com/tree-sitter-grammars/tree-sitter-xml](https://github.com/tree-sitter-grammars/tree-sitter-xml) | --- | `v0.7.0` | --- |
| [https://github.com/tree-sitter-grammars/tree-sitter-make](https://github.com/tree-sitter-grammars/tree-sitter-make) | --- | `v1.1.1` | `v1.0.0` |

This table is only a quick reference. See [`regist.json`](https://raw.githubusercontent.com/qxxt/tree-sitter-abi-regist/refs/heads/master/regist.json) for the full list of recorded releases.

## JSON format

The registry is stored in `regist.json`. It is organized by repo URL, with each repo containing its tagged releases.

```json
{
  "https://github.com/tree-sitter/tree-sitter-go": {
    "v0.25.0": {
      "hash": "6048bfc6e5238eaf062c2221bd934489c39fbb61",
      "language_version": {
        "src/parser.c": 15
      }
    },
    "v0.23.4": {
      "hash": "3c3775faa968158a8b4ac190a7fda867fd5fb748",
      "language_version": {
        "src/parser.c": 14
      }
    }
  },
  "https://github.com/tree-sitter-grammars/tree-sitter-markdown": {
    "v0.5.4": {
      "hash": "41ff24a6c775492c543b09228aeb98d1cd2b3a0f",
      "language_version": {
        "tree-sitter-markdown-inline/src/parser.c": 15,
        "tree-sitter-markdown/src/parser.c": 15
      }
    },
    "v0.5.3": {
      "hash": "f969cd3ae3f9fbd4e43205431d0ae286014c05b5",
      "language_version": {
        "tree-sitter-markdown-inline/src/parser.c": 15,
        "tree-sitter-markdown/src/parser.c": 15
      }
    }
  }
}
```

Each release entry contains:

| Field | Description |
|---|---|
| `hash` | The Git commit hash associated with the tag. |
| `language_version` | An object mapping each `parser.c` file path (relative to the repo root) to its Tree-sitter ABI version. |

A repo may contain multiple parsers, each with its own ABI version. For example, [tree-sitter-markdown](https://github.com/tree-sitter-grammars/tree-sitter-markdown) contains two parsers:

```json
"language_version": {
  "tree-sitter-markdown-inline/src/parser.c": 15,
  "tree-sitter-markdown/src/parser.c": 15
}
```

Some older releases may not even define LANGUAGE_VERSION in their [parser.c](https://api.github.com/repos/tree-sitter/tree-sitter-go/contents/src/parser.c?ref=0.1.2). In such cases, the registry assigns them a version of 0:

```json
    ...
    "v0.1.2": {
      "hash": "b60e5cbc723adfeb6781ecbef76be2348fc7f34f",
      "language_version": {
        "src/parser.c": 0
      }
    },
    ...
```

A value of 0 indicates that LANGUAGE_VERSION is not explicitly defined, rather than representing an actual ABI version.

## Contributing

Contributions are welcome! `generate.py` is provided to collect ABI information from a repo.

To update the registry:

1. Clone this repo.
2. Run the generator:

```sh
python3 generate.py <repo> # eg https://github.com/tree-sitter/tree-sitter-go
```
2. Run the generator with a repository URL:

```sh
python3 generate.py https://github.com/tree-sitter/tree-sitter-go
```

> **Note:** The GitHub API has rate limits (60 per hour for unauthenticated API requests). You can provide a GitHub personal access token through `GITHUB_TOKEN` to increase your API requests:
>
> ```sh
> GITHUB_TOKEN=YOUR_GITHUB_TOKEN python3 generate.py https://github.com/tree-sitter/tree-sitter-go
> ```

3. You can submit a pull request with the updated `regist.json`.

## Tag ordering

Tags are sorted in descending order using Git's `--sort=-version:refname`. This generally keeps version-style tags (e.g. `v0.25.0`, `v0.20.0`, `v0.19.1`) in descending order.

However, Git's version sorting is not a strict Semantic Versioning sort. It compares the entire tag name, including any prefixes. For example, a tag named `rust-0.19.1` may appear after a tag named `v0.1.0`, even though its version would otherwise place it above them.