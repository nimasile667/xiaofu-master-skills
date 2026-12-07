#!/usr/bin/env python3
"""Validate an approved short-video learning record in the governed Wiki."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path


CATEGORY_DIRS = {
    "项目": "01-项目",
    "资产": "02-资产",
    "资源": "03-资源",
    "辅助": "04-辅助",
    "Skill": "05-Skill",
    "归档": "06-归档",
}
BUSINESS_DOMAINS = {"品牌内容", "产品演示", "教育内容", "创意短片"}
STATUSES = {"draft", "active", "archived", "superseded", "disputed"}
REQUIRED_FIELDS = {
    "title",
    "type",
    "category",
    "domain",
    "status",
    "created",
    "updated",
    "sources",
    "tags",
}
REQUIRED_SECTIONS = ["摘要", "核心内容", "关系", "来源依据", "相关页面"]
LEARNING_FIELDS = {
    "case_id",
    "learning_status",
    "approved_on",
    "approval_basis",
}
PREFERENCE_KINDS = {"preference", "finalized-package"}
EFFECT_KIND = "effect"
REFERENCE_KIND = "reference"
FINAL_PACKAGE_FIELDS = {
    "final_artifact",
    "finalization_phrase",
    "target_pages",
    "final_decisions",
}
HABIT_FIELDS = {"confirmed_reason", "reason_status", "habit_scope"}
PREFERENCE_FIELDS = FINAL_PACKAGE_FIELDS | HABIT_FIELDS
EFFECT_FIELDS = {"render_evidence", "visible_evidence", "qa_result"}
REFERENCE_FIELDS = {"reference_video", "raw_sha256", "quality_basis", "method_status"}
SPECIALIZED_FIELDS = PREFERENCE_FIELDS | EFFECT_FIELDS | REFERENCE_FIELDS
HABIT_SCOPES = {"project", "domain", "global-personal"}
QA_RESULTS = {"pass", "fail", "mixed"}
VIDEO_SUFFIXES = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
FINALIZATION_PHRASE = "适用小付master收录/学习"
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def _parse_frontmatter(text: str) -> tuple[dict[str, object], str, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, ["missing YAML frontmatter"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, text, ["unclosed YAML frontmatter"]

    data: dict[str, object] = {}
    active_list: str | None = None
    for raw in lines[1:end]:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("-") and active_list:
            item = _unquote(stripped[1:].strip())
            assert isinstance(data[active_list], list)
            data[active_list].append(item)
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:\s*(.*))?$", stripped)
        if not match:
            errors.append(f"unsupported frontmatter line: {stripped}")
            active_list = None
            continue
        key, raw_value = match.groups()
        if key in data:
            errors.append(f"duplicate frontmatter key: {key}")
            active_list = None
            continue
        value = (raw_value or "").strip()
        if value == "":
            data[key] = []
            active_list = key
        elif value == "[]":
            data[key] = []
            active_list = None
        else:
            data[key] = _unquote(value)
            active_list = None
    return data, "\n".join(lines[end + 1 :]), errors


def _valid_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))


def _resolve_target(vault: Path, wikilink: str) -> Path | None:
    match = WIKILINK.search(wikilink)
    if not match:
        return None
    # Rebuild from POSIX-style Obsidian segments without depending on host separator.
    candidate = vault.joinpath(*match.group(1).replace("\\", "/").split("/"))
    choices = [candidate]
    if candidate.suffix == "":
        choices.append(candidate.with_suffix(".md"))
    return next((path for path in choices if _inside(path, vault) and path.is_file()), None)


def _vault_domains(vault: Path) -> set[str]:
    config = vault / "xiaofu-domains.json"
    if not config.exists():
        return BUSINESS_DOMAINS | {"通用灵感"}
    try:
        names = json.loads(config.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise ValueError("cannot read xiaofu-domains.json as UTF-8 JSON") from exc
    if not isinstance(names, list) or not names:
        raise ValueError("xiaofu-domains.json must be a nonempty array of business names")
    for name in names:
        if (not isinstance(name, str) or not name.strip() or name != name.strip()
                or name in {".", "..", "通用灵感"} or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)):
            raise ValueError("each business name must be a single portable directory name")
    return set(names) | {"通用灵感"}


def _domains_in(path: Path, vault: Path, domains: set[str]) -> set[str]:
    try:
        return domains.intersection(path.resolve().relative_to(vault.resolve()).parts)
    except ValueError:
        return set()


def _inside(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def _validate_resolving_wikilink(
    result: ValidationResult, vault: Path, value: object, field_name: str
) -> None:
    if not isinstance(value, str) or not WIKILINK.search(value):
        result.errors.append(f"{field_name} must be an Obsidian Wikilink")
    elif _resolve_target(vault, value) is None:
        result.errors.append(f"{field_name} target missing: {value}")


def _validate_final_decisions(result: ValidationResult, value: object) -> None:
    if not isinstance(value, list) or not value:
        result.errors.append("final_decisions must contain at least one frozen item")
        return
    seen: set[tuple[str, str, str, str]] = set()
    for item in value:
        if not isinstance(item, str):
            result.errors.append("final_decision must be a pipe-delimited string")
            continue
        fields = [part.strip() for part in item.split("|")]
        if len(fields) != 8:
            result.errors.append("final_decision must contain 8 pipe-delimited fields")
            continue
        (
            artifact_kind,
            artifact_id,
            format_id,
            segment_id,
            version,
            decision,
            status,
            duration,
        ) = fields
        if not all((artifact_id, format_id, segment_id, version)):
            result.errors.append("final_decision identifiers must be non-empty")
        identity = (artifact_id, format_id, segment_id, version)
        if identity in seen:
            result.errors.append("duplicate final_decision identity")
        seen.add(identity)
        if decision != "adopted" or status != "final":
            result.errors.append("final_decision must be adopted and final")
        if artifact_kind == "asset":
            if segment_id.lower() != "na":
                result.errors.append("asset final_decision segment_id must be na")
            if duration.lower() != "na":
                result.errors.append("asset final_decision duration must be na")
        elif artifact_kind == "seedance-prompt":
            if segment_id.lower() in {"na", "asset"}:
                result.errors.append(
                    "seedance-prompt requires a real segment_id and duration >0 and <=30"
                )
                continue
            try:
                duration_seconds = float(duration)
            except ValueError:
                result.errors.append(
                    "seedance-prompt requires a real segment_id and duration >0 and <=30"
                )
                continue
            if not (duration_seconds > 0 and duration_seconds <= 30):
                result.errors.append("final_decision duration must be >0 and <=30")
        else:
            result.errors.append(f"invalid final_decision artifact_kind: {artifact_kind}")


def _has_video_container_signature(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            header = handle.read(16)
    except OSError:
        return False
    if len(header) >= 8 and header[4:8] == b"ftyp":
        return True
    if header.startswith(b"\x1aE\xdf\xa3"):
        return True
    return len(header) >= 12 and header[:4] == b"RIFF" and header[8:12] == b"AVI "


def validate_record(note: Path, vault: Path, *, page_only: bool = False) -> ValidationResult:
    result = ValidationResult()
    note = Path(note)
    vault = Path(vault)
    wiki = vault / "wiki"
    try:
        domains = _vault_domains(vault)
    except ValueError as exc:
        result.errors.append(str(exc))
        return result
    if not note.is_file():
        result.errors.append(f"note missing: {note}")
        return result
    if not _inside(note, wiki):
        result.errors.append("note must be inside vault/wiki")
        return result

    text = note.read_text(encoding="utf-8-sig")
    data, body, parse_errors = _parse_frontmatter(text)
    result.errors.extend(parse_errors)

    for field_name in sorted(REQUIRED_FIELDS - data.keys()):
        result.errors.append(f"missing frontmatter field: {field_name}")

    category = data.get("category")
    domain = data.get("domain")
    status = data.get("status")
    relative = note.resolve().relative_to(wiki.resolve())

    if not isinstance(category, str) or category not in CATEGORY_DIRS:
        result.errors.append(f"invalid category: {category}")
    elif not relative.parts or relative.parts[0] != CATEGORY_DIRS[category]:
        result.errors.append("category path mismatch")
    if not isinstance(domain, str) or domain not in domains:
        result.errors.append(f"invalid domain: {domain}")
    elif domains.intersection(relative.parts[:-1]) != {domain}:
        result.errors.append("domain path mismatch")
    if not isinstance(status, str) or status not in STATUSES:
        result.errors.append(f"invalid status: {status}")
    for field_name in ("created", "updated"):
        if field_name in data and not _valid_date(data[field_name]):
            result.errors.append(f"invalid date: {field_name}")

    for section in REQUIRED_SECTIONS:
        if not re.search(rf"(?m)^##\s+{re.escape(section)}\s*$", body):
            result.errors.append(f"missing section: {section}")

    sources = data.get("sources")
    has_valid_raw_source = False
    if not isinstance(sources, list) or not sources:
        result.errors.append("sources must contain at least one durable Wikilink")
    else:
        for source in sources:
            if not isinstance(source, str) or not WIKILINK.search(source):
                result.errors.append(f"source is not an Obsidian Wikilink: {source}")
            elif _resolve_target(vault, source) is None:
                result.errors.append(f"source target missing: {source}")
            else:
                match = WIKILINK.search(source)
                assert match is not None
                source_path = match.group(1).replace("\\", "/")
                if source_path.startswith("raw/"):
                    source_target = _resolve_target(vault, source)
                    assert source_target is not None
                    if not _inside(source_target, vault / "raw"):
                        result.errors.append("Raw source must resolve inside vault/raw")
                    else:
                        source_domains = _domains_in(source_target, vault, domains)
                        if len(source_domains) != 1:
                            result.errors.append(
                                "Raw source must identify exactly one known domain"
                            )
                        elif domain not in source_domains:
                            result.errors.append("Raw source domain mismatch")
                        else:
                            has_valid_raw_source = True
        if not page_only and not has_valid_raw_source:
            result.errors.append("learning record requires at least one Raw source")

    tags = data.get("tags")
    if not isinstance(tags, list) or not tags:
        result.errors.append("tags must contain at least one value")

    if not page_only:
        for field_name in sorted(LEARNING_FIELDS - data.keys()):
            result.errors.append(f"missing learning field: {field_name}")
        if data.get("learning_status") != "approved":
            result.errors.append("learning_status must be approved")
        if data.get("approval_basis") != "user-explicit":
            result.errors.append("approval_basis must be user-explicit")
        if "approved_on" in data and not _valid_date(data["approved_on"]):
            result.errors.append("invalid date: approved_on")
        if "case_id" in data and not re.fullmatch(
            r"SV-\d{8}-\d{3}", str(data["case_id"])
        ):
            result.errors.append("case_id must match SV-YYYYMMDD-NNN")

        learning_kind = data.get("learning_kind")
        if learning_kind is None and SPECIALIZED_FIELDS.intersection(data):
            result.errors.append("specialized learning fields require learning_kind")
        elif learning_kind is not None and (
            not isinstance(learning_kind, str)
            or learning_kind not in (PREFERENCE_KINDS | {EFFECT_KIND, REFERENCE_KIND})
        ):
            result.errors.append(f"invalid learning_kind: {learning_kind}")

        if isinstance(learning_kind, str) and learning_kind in PREFERENCE_KINDS:
            required_fields = (
                PREFERENCE_FIELDS
                if learning_kind == "preference" or HABIT_FIELDS.intersection(data)
                else FINAL_PACKAGE_FIELDS
            )
            for field_name in sorted(required_fields - data.keys()):
                result.errors.append(f"missing preference field: {field_name}")

            if "final_artifact" in data:
                _validate_resolving_wikilink(
                    result, vault, data["final_artifact"], "final_artifact"
                )
                if isinstance(data["final_artifact"], str):
                    final_target = _resolve_target(vault, data["final_artifact"])
                    if final_target is not None:
                        if not _inside(final_target, vault / "wiki" / "02-资产"):
                            result.errors.append(
                                "final_artifact must be inside wiki/02-资产"
                            )
                        final_domains = _domains_in(final_target, vault, domains)
                        if final_domains != {domain}:
                            result.errors.append("final_artifact domain mismatch")
            if learning_kind == "preference" or HABIT_FIELDS.intersection(data):
                confirmed_reason = data.get("confirmed_reason")
                if not isinstance(confirmed_reason, str) or not confirmed_reason.strip():
                    result.errors.append("confirmed_reason must be non-empty")
                if data.get("reason_status") != "confirmed":
                    result.errors.append("reason_status must be confirmed")
                if not isinstance(data.get("habit_scope"), str) or data["habit_scope"] not in HABIT_SCOPES:
                    result.errors.append(
                        "habit_scope must be project, domain, or global-personal"
                    )
            if data.get("finalization_phrase") != FINALIZATION_PHRASE:
                result.errors.append(
                    f"finalization_phrase must equal {FINALIZATION_PHRASE}"
                )
            target_pages = data.get("target_pages")
            if not isinstance(target_pages, list) or not target_pages:
                result.errors.append("target_pages must contain at least one Wikilink")
            else:
                for target_page in target_pages:
                    _validate_resolving_wikilink(
                        result, vault, target_page, "target_page"
                    )
                    if isinstance(target_page, str):
                        target = _resolve_target(vault, target_page)
                        if target is not None:
                            if not _inside(target, vault / "wiki"):
                                result.errors.append(
                                    "target_page must resolve inside vault/wiki"
                                )
                            else:
                                target_domains = _domains_in(target, vault, domains)
                                if target_domains != {domain}:
                                    result.errors.append("target_page domain mismatch")
                                if target.name.lower() in {"index.md", "log.md"}:
                                    result.errors.append(
                                        "target_page must be a content page, not an index or log"
                                    )
            _validate_final_decisions(result, data.get("final_decisions"))

        if learning_kind == EFFECT_KIND:
            for field_name in sorted(EFFECT_FIELDS - data.keys()):
                result.errors.append(f"missing effect field: {field_name}")
            render_evidence = data.get("render_evidence")
            if "render_evidence" in data:
                _validate_resolving_wikilink(
                    result, vault, render_evidence, "render_evidence"
                )
                if isinstance(render_evidence, str):
                    render_target = _resolve_target(vault, render_evidence)
                    if render_target is not None:
                        if not _inside(render_target, vault / "raw"):
                            result.errors.append(
                                "render_evidence must be a durable Raw video"
                            )
                        if render_target.suffix.lower() not in VIDEO_SUFFIXES:
                            result.errors.append(
                                "render_evidence must link to a video file"
                            )
                        elif not _has_video_container_signature(render_target):
                            result.errors.append(
                                "render_evidence has no recognized video container signature"
                            )
                        render_domains = _domains_in(render_target, vault, domains)
                        if render_domains != {domain}:
                            result.errors.append("render_evidence domain mismatch")
            visible_evidence = data.get("visible_evidence")
            if not isinstance(visible_evidence, str) or not visible_evidence.strip():
                result.errors.append("visible_evidence must be non-empty")
            if not isinstance(data.get("qa_result"), str) or data["qa_result"] not in QA_RESULTS:
                result.errors.append("qa_result must be pass, fail, or mixed")

        if learning_kind == REFERENCE_KIND:
            for field_name in sorted(REFERENCE_FIELDS - data.keys()):
                result.errors.append(f"missing reference field: {field_name}")
            if category != "资源":
                result.errors.append("reference record must be in 03-资源")
            if domain != "通用灵感":
                result.errors.append("reference record must use 通用灵感")
            if data.get("quality_basis") != "user-selected":
                result.errors.append("quality_basis must be user-selected")
            if data.get("method_status") != "candidate":
                result.errors.append("reference method_status must remain candidate")
            reference = data.get("reference_video")
            _validate_resolving_wikilink(result, vault, reference, "reference_video")
            if isinstance(reference, str):
                target = _resolve_target(vault, reference)
                if target is not None:
                    if not _inside(target, vault / "raw" / "03-资源" / "通用灵感"):
                        result.errors.append("reference_video must be in raw/03-资源/通用灵感")
                    if target.suffix.lower() not in VIDEO_SUFFIXES or not _has_video_container_signature(target):
                        result.errors.append("reference_video must be a recognized video file")
                    if not isinstance(sources, list) or reference not in sources:
                        result.errors.append("reference_video must appear in sources")
                    if _inside(target, vault / "raw" / "03-资源" / "通用灵感"):
                        digest = hashlib.sha256()
                        with target.open("rb") as source:
                            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                                digest.update(chunk)
                        if data.get("raw_sha256") != digest.hexdigest():
                            result.errors.append("raw_sha256 mismatch")

    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path, help="Wiki Markdown note to validate")
    parser.add_argument("--vault", type=Path, default=os.environ.get("XIAOFU_VAULT"),
                        help="Vault root (or set XIAOFU_VAULT)")
    parser.add_argument(
        "--page-only",
        action="store_true",
        help="Validate the ordinary Wiki page contract without approval fields",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable output")
    args = parser.parse_args(argv)
    if not args.vault:
        parser.error("provide --vault or set XIAOFU_VAULT")
    result = validate_record(args.note, args.vault, page_only=args.page_only)
    payload = {"ok": result.ok, "errors": result.errors, "warnings": result.warnings}
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("PASS" if result.ok else "FAIL")
        for error in result.errors:
            print(f"ERROR: {error}")
        for warning in result.warnings:
            print(f"WARNING: {warning}")
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
