"""Generate an offline review page and validate human decision exports."""
from __future__ import annotations

import argparse
from datetime import date
import json
import os
from pathlib import Path
import sys
from urllib.parse import quote
from zipfile import BadZipFile
from xml.etree.ElementTree import ParseError

from review_workbook import (
    confined, digest, directory_contents, prepare, verified_manifest, write_json,
)


def local_link(path: str, directory: Path) -> str:
    try:
        return quote(Path(os.path.relpath(path, directory)).as_posix(), safe='/')
    except ValueError:
        return Path(path).as_uri()


def build(args: argparse.Namespace) -> None:
    prepare(args)
    render_page(confined(args.review_dir, args.work_root))


def render_page(directory: Path) -> None:
    manifest_path = directory / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    files_by_task = {}
    titles = {}
    for file in manifest['evidence']:
        files_by_task.setdefault(file['task_id'], {})[Path(file['name']).suffix] = local_link(file['path'], directory)
        if Path(file['name']).suffix == '.pptx':
            titles[file['task_id']] = Path(file['name']).stem
    cards = [
        dict(number=row[0], id=row[1], topic=row[2], short_title=titles[row[1]], source=row[3],
             category=row[5], constraint=task.get('category'), files=files_by_task[row[1]])
        for row, task in zip(manifest['rows'], manifest['tasks'], strict=True)
    ]
    model = json.dumps(dict(manifest_sha256=digest(manifest_path), registry=manifest['registry'], cards=cards),
                       ensure_ascii=False).replace('<', '\\u003c')
    template = Path(__file__).with_suffix('.html').read_text(encoding='utf-8')
    (directory / 'review.html').write_text(template.replace('__REVIEW_MODEL__', model), encoding='utf-8')


def read_decisions(directory: Path, decision_file: Path) -> dict:
    manifest, manifest_hash = verified_manifest(directory)
    if not (directory / 'review.html').is_file():
        raise ValueError('缺少当前批次 HTML 审阅页')
    raw = json.loads(decision_file.read_text(encoding='utf-8-sig'))
    if raw['schema'] != 1 or raw['manifest_sha256'] != manifest_hash:
        raise ValueError('审阅决定不属于该批次快照')
    conclusion = raw['conclusion']
    if conclusion not in ('通过', '修改后再审'):
        raise ValueError('请明确选择批次结论')
    reviewer = raw['reviewer'].strip()
    review_date = date.fromisoformat(raw['review_date']).isoformat()
    if not reviewer:
        raise ValueError('请填写审核人')
    note = raw['note'].strip()
    by_id = {entry['task_id']: entry for entry in raw['tasks']}
    if len(by_id) != len(raw['tasks']) or set(by_id) != {row[1] for row in manifest['rows']}:
        raise ValueError('审阅决定的任务覆盖不完整或存在重复')

    decisions = []
    for original, task in zip(manifest['rows'], manifest['tasks'], strict=True):
        if directory_contents(Path(original[6])) != original[7]:
            raise ValueError('目录内容已变化，必须重新审阅')
        entry = by_id[original[1]]
        primary, secondary = entry['primary'], entry['secondary']
        registry = manifest['registry']
        if (primary and primary not in registry) or (secondary and secondary not in registry.get(primary, [])):
            raise ValueError('一级二级不匹配或枚举非法')
        selected = (primary + ('/' + secondary if secondary else '')) if primary else original[5]
        constraint = task.get('category')
        if constraint and selected != constraint and not ('/' not in constraint and selected.startswith(constraint + '/')):
            raise ValueError('人工修改与 API 指定分类冲突')
        decisions.append(dict(task_id=original[1], current_category=original[5],
                              selected_category=selected, needs_move=selected != original[5],
                              primary_only='/' not in selected, note=entry['note'].strip()))

    has_moves = any(entry['needs_move'] for entry in decisions)
    if conclusion == '修改后再审' and not (has_moves or note or any(entry['note'] for entry in decisions)):
        raise ValueError('请选择修改分类或填写批注，说明需要调整的内容')
    status = ('classification_changes_requested' if has_moves
              else 'changes_requested' if conclusion == '修改后再审' else 'approved')
    return dict(manifest_sha256=manifest_hash, review_sha256=digest(decision_file),
                reviewer=reviewer, review_date=review_date, note=note,
                conclusion=conclusion, status=status, decisions=decisions)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('build', 'read'):
        sub = commands.add_parser(command)
        sub.add_argument('--work-root', type=Path, required=True)
        sub.add_argument('--review-dir', type=Path, required=True)
        if command == 'build':
            sub.add_argument('--tasks', type=Path, required=True)
            sub.add_argument('--ccn-root', type=Path, required=True)
        else:
            sub.add_argument('--decision-file', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'build':
            build(args)
        else:
            directory = confined(args.review_dir, args.work_root)
            (directory / 'decisions.json').unlink(missing_ok=True)
            decisions = read_decisions(directory, args.decision_file)
            write_json(directory / 'decisions.json', decisions)
            print(decisions['status'])
    except (ValueError, TypeError, AttributeError, OSError, KeyError, BadZipFile, ParseError) as exc:
        print(f'[error] {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
