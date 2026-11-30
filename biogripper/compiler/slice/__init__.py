"""Slicing through ~/tools/bambu-agent/scripts/slice.sh (plan Task 13). No printer code here:
printing goes through the `bambu` CLI and skill (decision D9, docs/kit/printing.md)."""

from .slice_sh import SliceResult, parse_slice_info, slice_parts

__all__ = ["SliceResult", "parse_slice_info", "slice_parts"]
