import re

RE_RHBZ = re.compile(r'rhbz#(\d+)')
# Jira issue keys, e.g. "Resolves: RHCEPH-1234". Only looked for after
# "Resolves:" / "Related:" to avoid matching things like CVE-2024-1234.
RE_JIRA = re.compile(r'(?:Resolves|Related):[ \t]*([A-Z][A-Z0-9]+-\d+)\b')


def search_bug_references(text_blob):
    """Return list of bug refs found for provided txt

    A ref is either a bugzilla number (e.g. '1433685', from "rhbz#1433685")
    or a Jira key (e.g. 'RHCEPH-1234', from "Resolves: RHCEPH-1234").
    Use format_bug_reference() to render one.
    """

    if text_blob is None:
        return []

    return RE_RHBZ.findall(text_blob) + RE_JIRA.findall(text_blob)


def format_bug_reference(ref):
    """Render a ref from search_bug_references(): 'rhbz#1234' or 'RHCEPH-1'"""
    if ref.isdigit():
        return 'rhbz#%s' % ref
    return ref
