import argparse
import json
import os
import re
import subprocess
import warnings
from io import StringIO, TextIOWrapper
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

JSON_FILE = "regist.json"
TIMEOUT = 60
LANGUAGE_VERSION_RE = re.compile(r"^\s*#\s*define\s+LANGUAGE_VERSION\s+(\d+)\b")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
NO_API = False

def save2file (data):
    with NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=Path(JSON_FILE).parent,
        delete=False
    ) as f:
        json.dump(data, f, indent=2)
        f.write("\n")
        temp_file = f.name
    os.replace(temp_file, JSON_FILE)

def match_tag_objs(old_tag_obj, new_tag_obj):
    changed = False
    for tag, val in new_tag_obj.items():
        if tag in old_tag_obj and old_tag_obj[tag]["hash"] == val["hash"]:
            val["language_version"] = old_tag_obj[tag]["language_version"]
        else:
            changed = True
    return changed

def parse_language_version(buffio):
    for line in buffio:
        match = LANGUAGE_VERSION_RE.match(line)
        if match:
            return int(match.group(1))
    return 0

def get_api_url (repo, parser_c, tag):
    if NO_API:
        return None
    
    if repo.startswith("https://github.com/"):
        return "https://api.github.com/repos/{}/contents/{}?{}".format(
            repo.removeprefix("https://github.com/"),
            quote(parser_c, safe="/"),
            urlencode({"ref": tag})
        )
    return None

def get_language_version(dir, repo, parser_c, tag):
    api_url = get_api_url (repo, parser_c, tag)
    if api_url:
        request = Request(
            api_url,
            headers={"Accept": "application/vnd.github.raw+json"}
        )
        if GITHUB_TOKEN:
            request.add_header("Authorization", f"Bearer {GITHUB_TOKEN}")

        with urlopen(request, timeout=TIMEOUT) as response:
            with TextIOWrapper(response, encoding="utf-8") as buffio:
                return parse_language_version(buffio)

    else:
        result = subprocess.run([
            "git", "--git-dir", dir,
            "show", f"refs/tags/{tag}:{parser_c}"
        ], capture_output=True, text=True, check=True, timeout=TIMEOUT)        
        return parse_language_version(StringIO(result.stdout))
        
def get_parser_c (git_dir, tag):        
    result = subprocess.run([
        "git", "--git-dir", git_dir,
        "ls-tree", "-r", "--name-only",
        f"refs/tags/{tag}"
    ], capture_output=True, text=True, check=True, timeout=TIMEOUT)
    parser_c = {
        line for line in result.stdout.splitlines()
        if line.endswith("src/parser.c")
    }
    return parser_c

def init_repo(dir, repo):
    subprocess.run(["git", "init", "--bare", dir], check=True, timeout=TIMEOUT)
    subprocess.run([
        "git", "--git-dir", dir,
        "remote", "add", "origin", repo
    ], check=True, timeout=TIMEOUT)

    for key, value in [
            ("extensions.partialClone", "origin"),
            ("remote.origin.promisor", "true"),
            ("remote.origin.partialclonefilter", "blob:none"),
    ]:
        subprocess.run([
            "git", "--git-dir", dir,
            "config", key, value
        ], check=True, timeout=TIMEOUT)

    subprocess.run([
        "git", "--git-dir", dir,
        "fetch", "--depth=1", "--filter=blob:none",
        "origin", "refs/tags/*:refs/tags/*"
    ], check=True, timeout=TIMEOUT)

def get_new_tags (repo):
    result = subprocess.run([
        "git", "ls-remote",
        "--tags", "--refs",
        "--sort=-version:refname",
        repo
    ], capture_output=True, text=True, check=True, timeout=TIMEOUT)
    tags = {
        tag.removeprefix("refs/tags/"): {
            "hash": sha,
            "language_version": None
        }
        for line in result.stdout.splitlines()
        for sha, tag in [line.split()]
    }
    
    if len(tags) == 0:
        raise ValueError(f"Empty tags from {repo}")
    return tags

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", help="Git repository URL")
    return parser.parse_args()

def main ():    
    repo = parse_args().repo

    data = {}
    with open(JSON_FILE) as f:
        data = json.load(f)
    
    old_tags = data.get(repo, {})
    new_tags = get_new_tags(repo)    
    if not match_tag_objs(old_tags, new_tags):
        if len(old_tags) > len(new_tags):
            data[repo] = new_tags
            save2file(data)
        print("all good!")
        return

    with TemporaryDirectory() as dir:        
        init_repo(dir, repo)
        
        for tag, val in new_tags.items():
            if val["language_version"] is None:
                val["language_version"] = {}
                
                for parser_c in get_parser_c(dir, tag):
                    val["language_version"][parser_c] = get_language_version(
                        dir, repo, parser_c, tag
                    )

                    if val["language_version"][parser_c] == 0:
                            warnings.warn(
                                f"LANGUAGE_VERSION not found in [{tag}] {parser_c}",
                                UserWarning, stacklevel=2)
                    print("\"{}\": \"{}\" {}".format(
                        tag, parser_c, val["language_version"][parser_c]
                    ))
        data[repo] = new_tags
        save2file(data)

if __name__ == "__main__":
    main()
