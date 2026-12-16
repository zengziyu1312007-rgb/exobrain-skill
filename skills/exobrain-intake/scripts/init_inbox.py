#!/usr/bin/env python3
"""Add a non-destructive _收件箱 workspace inside a user's local exobrain."""

import argparse
import json
from pathlib import Path
import sys

SKILL_DIR = Path(__file__).resolve().parents[1]

INBOX_README = """# 收件箱

把平时看到的文章链接、语音会议转录、项目复盘随手放进 `待处理/`（一件事一个 `.md` 或 `.txt` 文件）。

需要整理时，对支持本地文件的 AI 助手说：

> 用 exobrain-intake 处理 `_收件箱/待处理/` 里的新材料，按情报、会议、复盘分类核对后写回对应主题，并把原卡片移到 `已沉淀/`。

- `待处理/`：尚未整理的外部输入、草稿或转录。
- `已沉淀/`：已提取要点或确认“不收录（附理由）”的原始卡片，末尾记录处理日期和落点。
"""


def setup_inbox(destination, dry_run=False):
    raw = Path(destination).expanduser().absolute()
    if any(p.is_symlink() for p in [raw, *raw.parents]):
        raise ValueError("目标或上级目录是符号链接；请指定实际路径。")
    target = raw.resolve()
    if target == SKILL_DIR or SKILL_DIR in target.parents:
        raise ValueError("收件箱不能建在技能源码目录内。")
    repo = SKILL_DIR.parent.parent
    if (repo / "catalog.json").is_file() and (target == repo or repo in target.parents):
        raise ValueError("收件箱不能建在公开技能仓库内。")
    if target.exists() and not target.is_dir():
        raise ValueError("目标路径已存在且不是文件夹。")

    inbox = target / "_收件箱"
    pending = inbox / "待处理"
    archived = inbox / "已沉淀"
    readme = inbox / "README.md"

    created = []
    for folder in (pending, archived):
        if not folder.exists():
            created.append(str(folder.relative_to(target)))
            if not dry_run:
                folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not readme.exists():
        created.append(str(readme.relative_to(target)))
        if not dry_run:
            inbox.mkdir(parents=True, exist_ok=True, mode=0o700)
            with readme.open("x", encoding="utf-8", newline="\n") as handle:
                handle.write(INBOX_README)
            if sys.platform != "win32":
                readme.chmod(0o600)
    return target, created


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", help="个人外脑目录，例如 ~/my-exobrain")
    parser.add_argument("--dry-run", action="store_true", help="只预览将补建的目录和说明，不写入")
    args = parser.parse_args()
    try:
        target, created = setup_inbox(args.destination, args.dry_run)
    except (OSError, ValueError) as error:
        print(f"停止：{error}", file=sys.stderr)
        return 1
    print(json.dumps({"destination": str(target), "written": not args.dry_run, "created": created},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
