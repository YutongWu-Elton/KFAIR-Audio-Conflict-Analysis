# Provenance and integrity

- [Upstream revision](UPSTREAM_COMMIT.txt) and [source modifications](LOCAL_CHANGES.patch)
- [Full EMIS provenance](emis_full1248_provenance.json)
- [Realistic robustness provenance](realistic_robustness_provenance.json)
- [Current file inventory](FILE_MANIFEST.tsv)
- [Current SHA-256 checksums](SHA256SUMS.txt)

The inventory and checksums cover the current tracked files, excluding these two generated inventory files to avoid self-reference. They replace the old snapshot inventories, which remain available in Git history.

Verify the published files with Python 3.9+ and Git:

```bash
python scripts/check_repository.py
```

Maintainers regenerate the inventory after staging file changes:

```bash
git add -A
python scripts/check_repository.py --write
git add provenance/FILE_MANIFEST.tsv provenance/SHA256SUMS.txt
python scripts/check_repository.py
```

Historical source-status and output inventories describe the original experiment environment. They are provenance records, not current checkout listings.
