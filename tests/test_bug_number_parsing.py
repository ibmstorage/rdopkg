from rdopkg.utils.issues import format_bug_reference
from rdopkg.utils.issues import search_bug_references
import pytest


def test_patch_parsing_for_rhbz_numbers():
    data = [
        ('Resolves: rhbz#1433685', 'rhbz#1433685', 1433685),
        ('Related: rhbz#1433685', 'rhbz#1433685', 1433685),
        ('  Related:   \t  rhbz#1433685  ', 'rhbz#1433685', 1433685),
    ]

    # TODO logic here is convoluted as bz does not convey enough information
    # here search_bug_references should probably make it clear it's only
    # looking for rhbz#'s or return qualified rhbz#1234 entries and places
    # that consume it handle that cleanly

    for text, _, expected in data:
        assert str(expected) in search_bug_references(text)


def test_patch_parsing_for_jira_keys():
    data = [
        ('Resolves: RHCEPH-1234', ['RHCEPH-1234']),
        ('Related: RHCEPH-1234', ['RHCEPH-1234']),
        ('Resolves:RHCEPH-1234', ['RHCEPH-1234']),
        ('subject\n\nResolves: IBMCEPH-7\nSigned-off-by: A <a@b.c>',
         ['IBMCEPH-7']),
        ('Resolves: rhbz#1433685\nResolves: RHCEPH-1234',
         ['1433685', 'RHCEPH-1234']),
    ]
    for text, expected in data:
        assert search_bug_references(text) == expected


def test_patch_parsing_jira_keys_not_matched_loosely():
    # only after Resolves:/Related:, and not parts of other identifiers
    assert not search_bug_references('see RHCEPH-1234 for details')
    assert not search_bug_references('Fixes CVE-2024-1234')
    assert not search_bug_references('Resolves: cve-2024-1234')


def test_format_bug_reference():
    assert format_bug_reference('1433685') == 'rhbz#1433685'
    assert format_bug_reference('RHCEPH-1234') == 'RHCEPH-1234'


def test_patch_parsing_no_input():
    assert not search_bug_references('')


def test_patch_parsing_input_None():
    assert not search_bug_references(None)


def test_patch_parsing_no_bug_data_to_be_found():
    assert not search_bug_references(' foo bar blah bug found 1324')


@pytest.mark.skip(
    'unhandled content seen in wild that could be parsed for bug numbers')
def test_patch_parsing_for_rhbz_numbers_bad_seen_in_wild():
    data_variants_seen_in_wild = [
        ('Related rhbz: 1433685', 'rhbz#1433685', 1433685),
        ('Resolves rhbz: 1433685', 'rhbz#1433685', 1433685),
        ('Resolves: rhbz 1433685', 'rhbz#1433685', 1433685),
        ('Resolves: rhbz# 1433685', 'rhbz#1433685', 1433685),
        ('Resolves: rhbz #1433685', 'rhbz#1433685', 1433685),
    ]

    for text, _, expected in data_variants_seen_in_wild:
        assert str(expected) in search_bug_references(text)
