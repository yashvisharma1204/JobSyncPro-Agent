# JobSyncPro-Agent improvement patch

Copy these files into the repository, preserving their paths.

## Replace / add

- Add `SKILL.md` at the repository root.
- Delete the old `SKILLS.md` after adding `SKILL.md`.
- Replace `references/output_schema.json`.
- Replace `scripts/validate_output.py`.
- Replace `tests/test_validate_output.py`.
- Replace `tests/test_extract_resume.py`.
- Replace `requirements.txt`.

No changes are required to `scripts/extract_resume.py` for this patch.

## Install and test

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/validate_output.py examples/sample_evaluation.json
```

The validator now uses the JSON Schema as its single source of truth, so nested fields and unexpected properties are checked too.

Note: these changes have been prepared as a patch but have not been pushed to GitHub or tested in your repository's environment. Run the commands above after applying them.
