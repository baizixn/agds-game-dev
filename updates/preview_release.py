"""Read-only GitHub release client for the AGDS Codex public preview."""
import hashlib
from http.client import HTTPException
import io
import json
from pathlib import Path
import re
import stat
import time
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener
import zipfile
import zlib

_REPO = "baizixn/agds-game-dev"
_API = f"https://api.github.com/repos/{_REPO}/releases"
_ASSETS = f"https://github.com/{_REPO}/releases/download"
_TAG = re.compile(r"v0\.1\.0-preview\.([1-9][0-9]{0,8})")
_SUMS = "SHA256SUMS.txt"
_MIB = 1024 * 1024


class _AssetRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        dest = urlsplit(newurl)
        if (not req.full_url.startswith(_ASSETS + "/") or dest.scheme != "https"
                or dest.netloc != "release-assets.githubusercontent.com"):
            raise ValueError("发布地址发生意外跳转，已停止下载。")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _fetch(url, limit):
    deadline = time.monotonic() + 30
    data = bytearray()
    try:
        with build_opener(_AssetRedirect()).open(url, timeout=10) as response:
            if response.status != 200:
                raise ValueError("GitHub 没有返回完整文件。")
            while chunk := response.read1(65536):
                if time.monotonic() > deadline or len(data) + len(chunk) > limit:
                    raise ValueError("下载超时或文件超出大小限制。")
                data.extend(chunk)
    except (OSError, HTTPException) as exc:
        raise RuntimeError("无法读取 GitHub 公开发布，请检查网络或稍后重试。") from exc
    return data


def _zip_name(tag):
    return f"AGDS-GameDev-Collaboration-Codex-{tag[1:]}.zip"


def _assets(release, tag):
    if (release.get("draft") is not False or release.get("tag_name") != tag
            or not _TAG.fullmatch(tag)):
        return {}
    result = {}
    for name in (_zip_name(tag), _SUMS):
        matches = [a for a in release["assets"] if a["name"] == name]
        if len(matches) != 1:
            return {}
        asset = matches[0]
        if (asset["state"] != "uploaded" or
                asset["browser_download_url"] != f"{_ASSETS}/{tag}/{name}"):
            return {}
        result[name] = asset
    return result


def latest() -> str:
    """Find the highest numbered public Codex preview, including prereleases."""
    versions = {}
    try:
        for page in range(1, 11):
            releases = json.loads(_fetch(f"{_API}?per_page=100&page={page}", 8 * _MIB))
            if not isinstance(releases, list):
                raise ValueError("GitHub 发布列表格式有误。")
            for release in releases:
                tag = release["tag_name"]
                if _assets(release, tag):
                    versions[int(tag.rsplit(".", 1)[1])] = tag[1:]
            if len(releases) < 100:
                break
        else:
            raise ValueError("发布列表过长，无法确定最新版本。")
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError, UnicodeError) as exc:
        raise ValueError("无法解析 GitHub 发布列表。") from exc
    if not versions:
        raise ValueError("没有找到带完整附件的 Codex 公开预览版。")
    return versions[max(versions)]


def _read_asset(asset, limit):
    data = _fetch(asset["browser_download_url"], limit)
    digest = asset.get("digest")
    if len(data) != asset["size"] or (digest is not None and
            digest != "sha256:" + hashlib.sha256(data).hexdigest()):
        raise ValueError("附件大小或 GitHub 摘要不符。")
    return data


def _unpack(data, version, destination):
    files, paths = {}, {}
    total = 0
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if len(archive.infolist()) > 2048:
            raise ValueError("压缩包条目过多。")
        for item in archive.infolist():
            total += item.file_size
            if total > 32 * _MIB or item.file_size > 8 * _MIB:
                raise ValueError("解压内容过大。")
            kind = stat.S_IFDIR if item.is_dir() else stat.S_IFREG
            if (item.orig_filename != item.filename or item.flag_bits & 1
                    or item.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
                    or stat.S_IFMT(item.external_attr >> 16) not in (0, kind)
                    or item.external_attr & 0x440):
                raise ValueError("压缩包含特殊文件或不支持的格式。")
            # Restrict components to the public package's portable filenames.
            parts = item.filename.removesuffix("/").split("/")
            if len(parts) > 32 or any(
                not re.fullmatch(r"[A-Za-z0-9_.+ -]+", p) or p.endswith((".", " "))
                or re.fullmatch(r"CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9]", p.split(".")[0].rstrip(), re.I)
                for p in parts
            ):
                raise ValueError("压缩包含不安全的路径。")
            for i in range(1, len(parts) + 1):
                path = "/".join(parts[:i])
                key = path.lower()
                old = paths.get(key)
                explicit = i == len(parts)
                if old and (old[0] != path or old[1] == stat.S_IFREG or
                            (explicit and (old[2] or not item.is_dir()))):
                    raise ValueError("压缩包路径重复或冲突。")
                if explicit or not old:
                    paths[key] = (path, kind if explicit else stat.S_IFDIR, explicit)
            if not item.is_dir():
                files[item.filename] = archive.read(item)

    plugin = json.loads(files[".codex-plugin/plugin.json"])
    market = json.loads(files[".agents/plugins/marketplace.json"])
    entries = market["plugins"]
    if ("README.md" not in files or plugin["name"] != "agds-preview"
            or plugin["version"] != version or plugin["skills"] != "./skills/"
            or not any(re.fullmatch(r"skills/[^/]+/SKILL.md", path) for path in files)
            or market["name"] != "agds-bzx-preview" or len(entries) != 1
            or entries[0]["name"] != "agds-preview"
            or entries[0]["source"] != {"source": "local", "path": "./"}):
        raise ValueError("插件身份、版本、技能目录或市场来源不符。")
    for name, content in files.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as output:
            output.write(content)


def download(version: str, destination: Path) -> None:
    """Verify the exact tagged release and extract into a caller-owned empty stage."""
    tag = "v" + version
    if not _TAG.fullmatch(tag):
        raise ValueError("版本不属于 Codex 公开预览系列。")
    if destination.is_symlink() or not destination.is_dir() or any(destination.iterdir()):
        raise ValueError("请使用独立的空临时目录。")
    try:
        assets = _assets(json.loads(_fetch(f"{_API}/tags/{tag}", _MIB)), tag)
        if not assets:
            raise ValueError("未找到该版本的官方 Codex 包及校验文件。")
        name = _zip_name(tag)
        sums = _read_asset(assets[_SUMS], 65536).decode("utf-8-sig")
        expected = re.findall(rf"^([0-9a-fA-F]{{64}})[ \t]+\*?{re.escape(name)}\r?$", sums, re.M)
        if len(expected) != 1:
            raise ValueError("缺少唯一匹配的 SHA-256 校验值。")
        data = _read_asset(assets[name], 8 * _MIB)
        if hashlib.sha256(data).hexdigest() != expected[0].lower():
            raise ValueError("Codex 压缩包 SHA-256 校验失败。")
        _unpack(data, version, destination)
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError, UnicodeError,
            zipfile.BadZipFile, zlib.error, EOFError, NotImplementedError) as exc:
        raise ValueError("发布信息、压缩包或插件清单损坏或不完整。") from exc
